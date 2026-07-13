import os
from config import MAX_CHARS

# schema_get_file_content = types.FunctionDeclaration(
#     name="get_file_content",
#     description="Reads the contents of a file relative to the working directory, providing the first MAX_CHARS characters and indicating if the file was truncated",
#     parameters=types.Schema(
#         type=types.Type.OBJECT,
#         properties={
#             "file_path": types.Schema(
#                 type=types.Type.STRING,
#                 description="File path to read from, relative to the working directory (default is the working directory itself)",
#             ),
#         },
#         required=["file_path"],
#     ),
# )
schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Gets the content of a file (up to a fixed MAX_CHARS characters) relative to the working directory.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The file path of the file to read from, relative to the working directory.",
                },
            },
            "required": ["file_path"],
        },
    },
}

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