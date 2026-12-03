import unittest
from functions.run_python_file import run_python_file

test_cases =[
    {
        "working_dict": "calculator",
        "directory": ".",
        "args": None,
        "expected_result_regex": "Error: .* does not exist or is not a regular file",
    },
    {
        "working_dict": "calculator",
        "directory": "/bin",
        "args": None,
        "expected_result_regex": "Error:.*outside the permitted working directory",
    },
    {
        "working_dict": "calculator",
        "directory": "../",
        "args": None,
        "expected_result_regex": "Error:.*outside the permitted working directory",
    },
    {
        "working_dict": "calculator",
        "directory": "lorem.txt",
        "args": None,
        "expected_result_regex": "Error.* is not a Python file",
    },
    {
        "working_dict": "calculator",
        "directory": "pkg/morelorem.txt",
        "args": None,
        "expected_result_regex": "Error.* is not a Python file",
    },
    {
        "working_dict": "calculator",
        "directory": "/tmp/temp.txt",
        "args": None,
        "expected_result_regex": "Error:.*outside the permitted working directory",
    },
    {
        "working_dict": "calculator",
        "directory": "nonexistent.py",
        "args": None,
        "expected_result_regex": "Error.* does not exist or is not a regular file",
    },
    {
        "working_dict": "calculator",
        "directory": "../main.py",
        "args": None,
        "expected_result_regex": "Error:.*outside the permitted working directory",
    },
    {
        "working_dict": "calculator",
        "directory": "main.py",
        "args": None,
        "expected_result_regex": 'Usage: python main.py "<expression>"'
    },
    {
        "working_dict": "calculator",
        "directory": "main.py",
        "args": ["3 + 5"],
        "expected_result_regex": '.*8.*'
    },
    {
        "working_dict": "calculator",
        "directory": "tests.py",
        "args": None,
        "expected_result_regex": 'NO--ERRRR'
    },
]

class Test_run_python_file(unittest.TestCase):
    def test_case_execution(self) -> None:
        for item in test_cases:
            with self.subTest():
                work_dir= item["working_dict"]
                dir=item["directory"]
                exp_res_reg=item["expected_result_regex"]
                arguments:list[str]|None = item["args"]
                result = run_python_file(work_dir,dir, args=arguments)
                if exp_res_reg != 'NO--ERRRR':
                    tc_Result =self.assertRegex(result, exp_res_reg)
                    if tc_Result is not None: print(f'\n\nTest Case input: ("{work_dir}","{dir}")\n{tc_Result}')
                print(f'Test Case input: ("{work_dir}","{dir}")\nReturn: {result}\nExpected RegEx: "{exp_res_reg}"\n==> TC Passed\n\n')



if __name__ == "__main__":
    unittest.main()
