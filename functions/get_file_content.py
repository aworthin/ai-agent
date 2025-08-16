import os
from config import MAX_CHARS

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