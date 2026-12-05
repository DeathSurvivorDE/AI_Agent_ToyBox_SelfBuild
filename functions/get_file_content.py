
from os.path import isfile, commonpath, abspath, normpath, join

from config import MAX_CHARS

schema_get_file_content = {
    "type": "function",
    "function":{
        "name": "get_file_content",
        "description": "Reads a file in a specified directory relative to the working directroy, providing files content back as a string",
        "parameters":{
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "file path to file that is to be read, relative to the working directory (default in the working directroy itself)"
                }
            }
        }
    }
}

def get_file_content(working_directory:str, file_path:str)->str:
    try:
        working_dir_abs = abspath(working_directory)
        target_path = normpath(join(working_dir_abs, file_path))

        #Check if file is in working directory
        if commonpath([working_dir_abs, target_path]) != working_dir_abs:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        #check if file_path leads to a file
        if not isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_path, "r") as f:
            str_file_content = f.read(MAX_CHARS)
            if f.read(1): str_file_content += f"...\n[File '{file_path}' truncated at {MAX_CHARS} chracters]"

        return str_file_content
    except Exception as e:
        return f"ERROR: {e}"
