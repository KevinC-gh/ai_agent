import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Opens a Python file from a specified directory relative to the working directory, allowing files to be read",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to open files from, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Arguments that can be used to enhance function output",
                items=types.Schema(type=types.Type.STRING)
            )        
        },    
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        directory_clean = os.path.abspath(os.path.normpath(os.path.join(abs_working_dir, file_path)))
        valid_path = os.path.commonpath([directory_clean, abs_working_dir]) == abs_working_dir

        if valid_path == False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(directory_clean) == False:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if directory_clean.endswith(".py") == False:
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", directory_clean]        
        if args != None:
            command.extend(args)

        strlist = []
        sub = subprocess.run(command, cwd=abs_working_dir, capture_output=True, text=True, timeout=30)
        if sub.returncode != 0:
            strlist.append(f"Process exited with code {sub.returncode}")
        if sub.stdout != None:
            strlist.append(f"STDOUT: {sub.stdout}")
        if sub.stderr != None:
            strlist.append(f"STDERR: {sub.stderr}")
        if sub.stderr and sub.stdout == "":
            strlist.append("No output produced")
        return " ".join(strlist)
    
    except Exception as e:
        return f"Error: {e}"