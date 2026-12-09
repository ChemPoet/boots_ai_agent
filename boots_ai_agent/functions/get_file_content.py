import os

from config import MAX_CHARS


def get_file_content(working_directory: str, file_path: str) -> str:
    # Path Validation
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        # File Content
        try:
            with open(abs_file_path, "r") as f:
                file_content_string = f.read(MAX_CHARS)
                if f.read(MAX_CHARS+1):
                    file_content_string += f'[\n ...File "{file_path}" truncated at {MAX_CHARS} characters]'
                return file_content_string
            
        except Exception as e:
            return f"Error reading file content: {e}"
        
        
    except Exception as e:
        return f"Error validating path {e}"


schema_get_files_content = {
    "type": "function",
    "function": {
        "name": "get_files_content",
        "description": "Reads the file content if it is a valid file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to the desired file relative to the working directory (default is the working directory itself)",
                },
            },
            "required": {
                "file_path": {
                    "type": "string",
                    "description": "File path to the desired file relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
