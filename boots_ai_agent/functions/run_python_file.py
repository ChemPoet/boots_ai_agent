import os
import subprocess


def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    # Path Verification
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        
        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        # Subprocess
        try:
            command = ["python", abs_file_path]
            if args:
                command.extend(args)
            process_result = subprocess.run(
                command, 
                capture_output=True, 
                text=True, 
                timeout=30, 
                cwd=abs_working_dir, 
                check=False
                )
            output: list[str] = []
            if process_result.returncode != 0:
                output.append(f"Process exited with code {process_result.returncode}\n")
            if process_result.stdout and process_result.stderr == None:
                output.append(f"No output produced\n")
            if process_result.stdout:
                output.append(f"STDOUT:\n{process_result.stdout}")
            if process_result.stderr:
                output.append(f"STDERR:\n{process_result.stderr}")
            return "\n".join(output)
                
                
        except Exception as e:
            return f"Error: executing Python file: {e}"


    except Exception as e:
        return f"Error validating path: {e}"
    
    

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a specified Python file within the working directory and returns its output",
        "parameters": {
            "type": "object",
            "required": [ "file_path" ],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to run, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "description": "Optional list of arguments to pass to the Python script",
                    "items": {"type": "string"},
                },
            },
        },
    },
}
