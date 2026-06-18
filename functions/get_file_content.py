import os

from google.genai import types

from config import MAX_CHARS


def get_file_content(working_directory, file_path):
    abs_path_wd = os.path.abspath(working_directory)
    target_fp = os.path.normpath(os.path.join(abs_path_wd, file_path))
    # Checking if the target_dir falls within the working directory by seeing if the common directory is the same as the absolute wd
    valid_target_fp = os.path.commonpath([abs_path_wd, target_fp]) == abs_path_wd
    if not valid_target_fp:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_fp):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(target_fp, "r") as file_object:
            file_content_string = file_object.read(MAX_CHARS)
            if file_object.read(1):
                file_content_string += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
            return file_content_string
    except OSError as e:
        return f"Error: {e}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Return the content of a specific file as a string in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Pathway to the particular file, relative to the working directory",
            ),
        },
    ),
)
