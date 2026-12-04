import os.path
def get_files_info(working_directory: str, directory: str = ".") -> str:
    schema_get_files_info = {
        "type": "function",
        "function":{
            "name": "get_files_info",
            "description": "Lists files in a specified directory relative to the working directroy, providing file size and directory status",
            "parameters":{
                "type": "object",
                "properties": {
                    "directory": {
                        "type": "string",
                        "description": "Directory path to list files from, relative to the working directory ( default in the working directroy itself)"
                    }
                }
            }
        }
    }

    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir: return f'ERROR: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir): return f'ERROR: "{directory}" is not a directory'
        result:str = f'Success: "{directory}" is within the working directory\n'

        lFiles:list[str] = os.listdir(target_dir)
        lTup_files: list[tuple[str, int, bool]] = []
        for objects in lFiles:
            strFile = target_dir+"/"+objects
            file_size = os.path.getsize(strFile)
            is_dir = os.path.isdir(strFile)

            lTup_files.append((objects, file_size ,is_dir))

        for items in lTup_files:
            result += f"- {items[0]}: file_size={items[1]} bytes, is_dir={items[2]}\n"
        return result
    except Exception as e:
        return f"ERROR: {e}"
