import unittest
from functions.get_files_info import get_files_info


class Test_get_fiels_info(unittest.TestCase):
    def test_base_dir(self) -> None:
        result = get_files_info("calculator",".")
        tc_Result =self.assertRegex(result, "Success:.*")
        if tc_Result is not None: print(tc_Result)
        print(f'Test Case input: ("calculator",".")\nReturn: {result}\nExpected RegEx: "Success:.*"\n==> TC Passed')

    def test_bin_dir(self) -> None:
        result = get_files_info("calculator", "/bin")
        tc_Result = (self.assertRegex(result, "ERROR:.*outside the permitted working directory"))
        if tc_Result is not None: print(tc_Result)
        print(f'Test Case input: ("calculator","bin")\nReturn: {result}\nExpected RegEx: "ERROR:.*outside the permitted working directory"\n==> TC Passed')
    def test_testRoot_dir(self) -> None:
        result = get_files_info("calculator", "../")
        tc_Result=(self.assertRegex(result, "ERROR:.*outside the permitted working directory"))
        if tc_Result is not None: print(tc_Result)
        print(f'Test Case input: ("calculator","../")\nReturn: {result}\nExpected RegEx: "ERROR:.*outside the permitted working directory"\n==> TC Passed')

    def test_main_file(self) -> None:
        result = get_files_info("calculator","main.py")
        tc_Result = (self.assertRegex(result, "ERROR:.* not a directory"))
        if tc_Result is not None: print(tc_Result)
        print(f'Test Case input: ("calculator","main.py")\nReturn: {result}\nExpected RegEx: "ERROR:.* not a directory"\n==> TC Passed')


if __name__ == "__main__":
    unittest.main()
