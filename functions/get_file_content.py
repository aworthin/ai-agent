import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    abs_working_dirctory = os.path.abspath(working_directory)
    full_path=os.path.join(working_directory, file_path)
    abs_file_path=os.path.abspath(full_path)

    if not abs_file_path.startswith(abs_working_dirctory):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(abs_file_path):
        return f'Error: "File not found or is not a regular file: "{file_path}"'
    
    output=""
    try:
        with open(abs_file_path, "r") as f:
            output = f.read(MAX_CHARS)
            if os.path.getsize(abs_file_path) > MAX_CHARS:
                output += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return output
    
    except Exception as e:
        return f'Error reading file "{file_path}": {e}' 

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read the contents of the specified file and returns its contents, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file": types.Schema(
                type=types.Type.STRING,
                description="The file to read from, relative to the working directory.",
            ),
        },
    ),
)

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Reads and returns the first {MAX_CHARS} characters of the content from a specified file within the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file whose content should be read, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)