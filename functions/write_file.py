import os
# from google.genai import types

# schema_write_file = types.FunctionDeclaration(
#     name="write_file",
#     description="Writes to a file relative to the working directory, returning the number of characters written",
#     parameters=types.Schema(
#         type=types.Type.OBJECT,
#         properties={
#             "file_path": types.Schema(
#                 type=types.Type.STRING,
#                 description="File path to write to, relative to the working directory (default is the working directory itself)",
#             ),
#             "content": types.Schema(
#                 type=types.Type.STRING,
#                 description="Content to write to the file",
#             ),
#         },
#     ),
# )

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes to a file relative to the working directory, returning the number of characters written",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path of the file to write to, relative to the working directory.",
                },
                "content": {
                    "type": "string",
                    "description": "Content to write to the file.",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}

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