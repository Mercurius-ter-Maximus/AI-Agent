import os

from google.genai import types


def get_files_info(working_directory, directory="."):
    abs_path_wd = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_path_wd, directory))
    # Checking if the target_dir falls within the working directory by seeing if the common directory is the same as the absolute wd
    valid_target_dir = os.path.commonpath([abs_path_wd, target_dir]) == abs_path_wd
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    try:
        if directory == ".":
            directory_name = "current"
        else:
            directory_name = directory
        directory_info = f"Result for {directory_name} directory:\n"
        for item in os.listdir(target_dir):
            full_path = os.path.join(target_dir, item)
            size = os.path.getsize(full_path)
            dir_check = os.path.isdir(full_path)
            directory_info += f"- {item}: file_size={size} bytes, is_dir={dir_check}\n"
        return directory_info
    except OSError as e:
        return f"Error: {e}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
