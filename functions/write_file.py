import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes to or overwites specified file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to open files from, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content that will be written to the specified file",
            )
        },
    ),
)

def write_file(working_directory, file_path, content):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        directory_clean = os.path.abspath(os.path.normpath(os.path.join(abs_working_dir, file_path)))
        valid_path = os.path.commonpath([directory_clean, abs_working_dir]) == abs_working_dir

        if valid_path == False:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(directory_clean):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(os.path.dirname(directory_clean), exist_ok=True)

        with open(directory_clean, "w") as f:
            f.write(content)
            
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    except Exception as e:
        return f'Error: {e}'