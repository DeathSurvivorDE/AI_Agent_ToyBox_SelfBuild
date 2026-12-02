import unittest
from functions.get_file_content import get_file_content

test_cases_general =[
    {
        "working_dict": "calculator",
        "directory": ".",
        "expected_result_regex": "Error: File not found or is not a regular file.*"
    },
    {
        "working_dict": "calculator",
        "directory": "/bin",
        "expected_result_regex": "Error:.* outside the permitted working directory",
    },
    {
        "working_dict": "calculator",
        "directory": "../",
        "expected_result_regex": "Error:.* outside the permitted working directory",
    },

    {
        "working_dict": "calculator",
        "directory": "pkg",
        "expected_result_regex": "Error: File not found or is not a regular file.*"
    },
    {
        "working_dict": "calculator",
        "directory": "main.py",
        "expected_result_regex": ".*\ndef main\(\) -> None:\n.*"
    },
    {
        "working_dict": "calculator",
        "directory": "pkg/does_not_exist.py",
        "expected_result_regex": "Error: File not found or is not a regular file.*"
    },
    {
        "working_dict": "calculator",
        "directory": "/bin/cat",
        "expected_result_regex": "Error:.* outside the permitted working directory",
    },
    {
        "working_dict": "calculator",
        "directory": "pkg/calculator.py",
        "expected_result_regex": ".*def _apply_operator\(self, operators: list\[str\], values:.*"
    },
]

test_cases_lorem =[
    {
        "working_dict": "calculator",
        "directory": "lorem.txt",
        "expected_result_regex": ".*truncated at.*"
    },

]

class Test_get_fiels_info(unittest.TestCase):
    def test_cases_general_fullout(self) -> None:
        for item in test_cases_general:
            with self.subTest():
                work_dir= item["working_dict"]
                dir=item["directory"]
                exp_res_reg=item["expected_result_regex"]
                result = get_file_content(work_dir,dir)
                tc_Result =self.assertRegex(result, exp_res_reg)
                if tc_Result is not None: print(tc_Result)
                print(f'Test Case input: ("{work_dir}","{dir}")\nReturn: {result}\nExpected RegEx: "{exp_res_reg}"\n==> TC Passed\n\n')

    def test_cases_lorem_e(self) -> None:
        for item in test_cases_lorem:
            with self.subTest():
                work_dir= item["working_dict"]
                dir=item["directory"]
                exp_res_reg=item["expected_result_regex"]
                result = get_file_content(work_dir,dir)
                tc_Result =self.assertRegex(result, exp_res_reg)
                if tc_Result is not None: print(tc_Result)
                print(f"lorem.txt length: {len(result)}")
                print(f"lorem.txt truncated: {'truncated' in result}")



if __name__ == "__main__":
    unittest.main()
