import os
from functions.config import MAX_CHARS


def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    path_to_file = os.path.abspath(os.path.join(working_directory, file_path))
    if not path_to_file.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(path_to_file):
        return f'Error: File not found or is not a regular file: "{path_to_file}"'

    with open(path_to_file, "r") as f:
        file_content_string = f.read()
        if len(file_content_string) > MAX_CHARS:
            return f'{file_content_string[0:10]}' + f'[...File {file_path} truncated at 10000 characters]'
        return file_content_string

