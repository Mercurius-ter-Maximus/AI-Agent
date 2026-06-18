import os

from google.genai import types


def write_file(working_directory, file_path, content):
    abs_path_wd = os.path.abspath(working_directory)
    target_fp = os.path.normpath(os.path.join(abs_path_wd, file_path))
    valid_target_fp = os.path.commonpath([abs_path_wd, target_fp]) == abs_path_wd
    if not valid_target_fp:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    # Checking if file_path is not a directory as can't write to that
    if os.path.isdir(target_fp):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    # Creating the parent directories of the file_path
    parent_directory_fp = os.path.dirname(target_fp)
    os.makedirs(parent_directory_fp, exist_ok=True)
    try:
        with open(target_fp, "w") as file_object:
            file_object.write(content)
        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )
    except OSError as e:
        return f"Error: {e}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write the content to a specific file as a string in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path", "content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Pathway to the particular file, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content that will be written into the target file",
            ),
        },
    ),
)
