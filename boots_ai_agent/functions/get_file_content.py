import os

from config import MAX_CHARS


def get_file_content(working_directory: str, file_path: str) -> str:
    # Path Validation
    try:
        abs_working_dir = os.path.abspath(working_directory)
        #print(abs_working_dir)
        target_file = os.path.normpath(os.path.join(abs_working_dir, file_path))
        #print(target_file)
        if os.path.commonpath([abs_working_dir, target_file]) != abs_working_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        # File Content
        try:
            with open(target_file, "r") as f:
                file_content_string = f.read(MAX_CHARS)
                if f.read(MAX_CHARS+1):
                    file_content_string += f'[\n ...File "{file_path}" truncated at {MAX_CHARS} characters]'
                return file_content_string
            
        except Exception as e:
            return f"Error reading file content: {e}"
        
        
    except Exception as e:
        return f"Error validating path {e}"