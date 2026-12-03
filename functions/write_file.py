from os.path import abspath, normpath, join, commonpath, isdir,dirname
from os import makedirs

def write_file(working_directory: str, file_path:str, content:str)->str:
    try:
        working_dir_abs = abspath(working_directory)
        target_dir = normpath(join(working_dir_abs, file_path))

        # Will be True or False
        valid_target_dir = commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir: return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if isdir(target_dir): return f'Error: Cannot write to "{file_path}" as it is a directory'
        makedirs(dirname(target_dir), exist_ok=True)

        with open(target_dir, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"ERROR: {e}"
