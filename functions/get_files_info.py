import os

def get_files_info(working_directory, directory="."):
    abs_working_dirctory = os.path.abspath(working_directory)
    full_path=os.path.join(working_directory, directory)
    abs_full_path=os.path.abspath(full_path)

    if not abs_full_path.startswith(abs_working_dirctory):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(abs_full_path):
        return f'Error: "{directory}" is not a directory'

    output=[]
    try:
        for file_name in os.listdir(abs_full_path):
            full_file_name=os.path.join(abs_full_path, file_name)
            file_size=0
            file_size=os.path.getsize(full_file_name)
            is_dir=os.path.isdir(full_file_name)
            file_output=f"- {file_name}: file_size={file_size} bytes, is_dir={is_dir}"
            output.append(file_output)

        return "\n".join(output)
    except Exception as e:
        return f"Error list files: {e}"
