import unittest
from functions.get_files_info import get_files_info

test_cases =[
    {
        "working_dict": "calculator",
        "directory": ".",
        "expected_result_regex": ".*main.py: file_size=[\d]+ bytes, is_dir=False.*\n.*is_dir=True.*"
    },
    {
        "working_dict": "calculator",
        "directory": "/bin",
        "expected_result_regex": "ERROR:.*outside the permitted working directory",
    },
    {
        "working_dict": "calculator",
        "directory": "../",
        "expected_result_regex": "ERROR:.*outside the permitted working directory",
    },
    {
        "working_dict": "calculator",
        "directory": "main.py",
        "expected_result_regex": "ERROR:.* not a directory",
    },
    {
        "working_dict": "calculator",
        "directory": "pkg",
        "expected_result_regex": ".*calculator.py: file_size=[\d]+ bytes, is_dir=False.*"
    },

]

class Test_get_fiels_info(unittest.TestCase):
    def test_case_execution(self) -> None:
        for item in test_cases:
            with self.subTest():
                work_dir= item["working_dict"]
                dir=item["directory"]
                exp_res_reg=item["expected_result_regex"]
                result = get_files_info(work_dir,dir)
                tc_Result =self.assertRegex(result, exp_res_reg)
                if tc_Result is not None: print(tc_Result)
                print(f'Test Case input: ("{work_dir}","{dir}")\nReturn: {result}\nExpected RegEx: "{exp_res_reg}"\n==> TC Passed\n\n')



if __name__ == "__main__":
    unittest.main()
