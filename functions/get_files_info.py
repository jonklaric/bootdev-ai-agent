import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_absolute_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_absolute_path, directory))
        valid_target_dir = os.path.commonpath([working_dir_absolute_path, target_dir]) == working_dir_absolute_path
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        for f in os.listdir(target_dir):
            f_is_directory = os.path.isdir(os.path.join(target_dir, f))
            f_size = os.path.getsize(os.path.join(target_dir, f))
            f_file_info = f" - {f}: file_size={f_size} bytes, is_dir={f_is_directory}"
            print(f_file_info)
        return f'Success: "{directory}" is within the working directory'
    except Exception as e:
        return f'Error: {e}'