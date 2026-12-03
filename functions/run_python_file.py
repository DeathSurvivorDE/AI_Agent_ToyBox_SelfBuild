from os.path import abspath, normpath, join, commonpath, isfile
import subprocess


def run_python_file(working_directory:str, file_path:str, args: list[str]|None=None) -> str:
    try:
        working_dir_abs = abspath(working_directory)
        target_dir = normpath(join(working_dir_abs, file_path))

        # Will be True or False
        valid_target_dir = commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir: return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not isfile(target_dir): return f'Error: "{file_path}" does not exist or is not a regular file'
        if file_path[-3:] != ".py" :return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_dir]
        if not args is None : command.extend(args)

        processs_result = subprocess.run(command, capture_output=True, timeout=30, text=True)

        result:str = ""
        if processs_result.returncode != 0: result += f"Process exited wiht code{processs_result["returncode"]}\n"
        if len(processs_result.stderr) == 0 and len(processs_result.stdout) == 0: result += "No output produced\n"
        if len(processs_result.stdout) != 0: result += f"STDOUT: {processs_result.stdout}\n"
        if len(processs_result.stderr) != 0: result += f"STDERR: {processs_result.stderr}\n"
        return result
    except Exception as e:
        return f"Error: executing Python file: {e}"
