import os
import subprocess

from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    abs_path_wd = os.path.abspath(working_directory)
    target_fp = os.path.normpath(os.path.join(abs_path_wd, file_path))
    valid_target_fp = os.path.commonpath([abs_path_wd, target_fp]) == abs_path_wd
    if not valid_target_fp:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    # Checking if file_path exists and points to a regular file
    if not os.path.isfile(target_fp):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if not target_fp.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'
    try:
        command = ["python", target_fp]
        if args:
            command.extend(args)
        completed_object = subprocess.run(
            command,
            cwd=abs_path_wd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=30,
        )
        output_string = ""
        if completed_object.returncode > 0:
            output_string += f"Process exited with code {completed_object.returncode}"
        if not completed_object.stdout and not completed_object.stderr:
            output_string += f"No output produced"
        if completed_object.stdout or completed_object.stderr:
            output_string += (
                f"STDOUT: {completed_object.stdout} STDERR: {completed_object.stderr}"
            )
        return output_string

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Using the subprocess module to allow for the execution of Python files",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional parameters used by the Python file that is being executed by the subprocess module",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="The individual argument used by by the Python file",
                ),
            ),
        },
    ),
)
