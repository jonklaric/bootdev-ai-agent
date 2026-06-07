import os

from config import MAX_CHARS

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_dir_absolute_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_absolute_path, file_path))
        valid_target_file = os.path.commonpath([working_dir_absolute_path, target_file]) == working_dir_absolute_path
        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" is not a file'
        file_content = ""
        with open(target_file, "r") as file:
            file_content = file.read(MAX_CHARS)
            # After reading the first MAX_CHARS...
            next_char = file.read(1)
            if next_char != "":
                file_content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return file_content
    except Exception as e:
        return f'Error: {e}'