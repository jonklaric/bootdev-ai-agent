import os
import subprocess
from google.genai import types

# schema_run_python_file = types.FunctionDeclaration(
#     name="run_python_file",
#     description="Runs a Python file relative to the working directory, returning the output",
#     parameters=types.Schema(
#         type=types.Type.OBJECT,
#         properties={
#             "file_path": types.Schema(
#                 type=types.Type.STRING,
#                 description="File path to run, relative to the working directory (default is the working directory itself)",
#             ),
#             # "args": types.Schema(
#             #     type=types.Type.ARRAY,
#             #     description="Arguments to pass to the Python file",
#             # ),
#             "args": types.Schema(
#                 type=types.Type.ARRAY,
#                 items=types.Schema(
#                     type=types.Type.STRING,
#                 ),
#                 description="Arguments o pass to the Python file to run."
#             ),
#         },
#     ),
# )


schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a Python file relative to the working directory, returning the output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "file path of the Python file to run, relative to the working directory.",
                },
                "args": {
                    "type": "array",
                    "description": "List of arguments to pass to the Python file to run.",
                    "items": {
                        "type": "string",
                    },
                },
            },
            "required": ["file_path"],
        },
    },
}


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_absolute_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_absolute_path, file_path))
        valid_target_file = os.path.commonpath([working_dir_absolute_path, target_file]) == working_dir_absolute_path
        if not os.path.exists(target_file) or not os.path.isfile(target_file):
            # f'Error: "{file_path}" does not exist or is not a regular file'
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_file]
        if args is not None:
            command.extend(args)
        result_completed_process = subprocess.run(command, capture_output=True, text=True, timeout=30)
        output_string = ""
        if result_completed_process.returncode != 0:
            output_string += f"Process exited with code {result_completed_process.returncode}. "
        if result_completed_process.stderr is None and result_completed_process.stdout is None:
            output_string += "No output produced. "
        if result_completed_process.stdout is not None:
            output_string += f"STDOUT: {result_completed_process.stdout} "
        if result_completed_process.stderr is not None:
            output_string += f"STDERR: {result_completed_process.stderr} "
        return output_string
        #return result.stdout
    except Exception as e:
        return f"Error: executing Python file: {e}"