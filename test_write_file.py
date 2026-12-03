import unittest
from functions.write_file import write_file

test_cases =[
    {
        "working_dict": "calculator",
        "directory": ".",
        "content": "blablablablablablablablabla",
        "expected_result_regex": "Error: .* it is a directory",
    },
    {
        "working_dict": "calculator",
        "directory": "/bin",
        "content": "blablablablablablablablabla",
        "expected_result_regex": "Error:.*outside the permitted working directory",
    },
    {
        "working_dict": "calculator",
        "directory": "../",
        "content": "blablablablablablablablabla",
        "expected_result_regex": "Error:.*outside the permitted working directory",
    },
    {
        "working_dict": "calculator",
        "directory": "lorem.txt",
        "content": "wait, this isn't lorem ipsum",
        "expected_result_regex": "Succes.* \(28 characters written.",
    },
    {
        "working_dict": "calculator",
        "directory": "pkg/morelorem.txt",
        "content": "lorem ipsum dolor sit amet",
        "expected_result_regex": "Succes.* \(26 characters written.",
    },
    {
        "working_dict": "calculator",
        "directory": "/tmp/temp.txt",
        "content": "this should not be allowed",
        "expected_result_regex": "Error:.*outside the permitted working directory",
    },

]

class Test_get_fiels_info(unittest.TestCase):
    def test_case_execution(self) -> None:
        for item in test_cases:
            with self.subTest():
                work_dir= item["working_dict"]
                dir=item["directory"]
                exp_res_reg=item["expected_result_regex"]
                content = item["content"]
                result = write_file(work_dir,dir, content)
                tc_Result =self.assertRegex(result, exp_res_reg)
                if tc_Result is not None: print(tc_Result)
                print(f'Test Case input: ("{work_dir}","{dir}")\nReturn: {result}\nExpected RegEx: "{exp_res_reg}"\n==> TC Passed\n\n')



if __name__ == "__main__":
    unittest.main()
