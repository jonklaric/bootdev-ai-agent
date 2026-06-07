import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir_absolute_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_absolute_path, file_path))
        valid_target_file = os.path.commonpath([working_dir_absolute_path, target_file]) == working_dir_absolute_path
        if not valid_target_file:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        target_file_parent_directory = os.path.dirname(target_file)
        os.makedirs(target_file_parent_directory, exist_ok=True)
        chars_written = -1
        with open(target_file, "w") as file:
            chars_written = file.write(content)
        if chars_written != len(content):
            return f'Error: Failed to write all {len(content)} characters to "{file_path}"'
        return f'Success: {chars_written} characters written to "{file_path}"'
    except Exception as e:
        return f'Error: {e}'