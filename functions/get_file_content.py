import os
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Opens files in in a specified directory relative to the working directory, allowing files to be read",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to open files from",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        directory_clean = os.path.abspath(os.path.normpath(os.path.join(working_directory, file_path)))
        valid_path = os.path.commonpath([directory_clean, abs_working_dir]) == abs_working_dir
        
        if valid_path == False:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(directory_clean) == False:
            return f'Error: File not found or is not a regular file: "{file_path}"'
    
        max_chars = 10000
        with open(directory_clean, "r") as f:
            file_content_string = f.read(max_chars)
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {max_chars} characters]'
            return file_content_string

    except Exception as e:
        return f'Error: {e}'