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
            if args != None:
                command.extend(args)
            process_result = subprocess.run(command, capture_output=True, text=True, timeout=30, cwd=abs_working_dir, check=False)
            output_str = ""
            if process_result.returncode != 0:
                output_str = output_str + (f"Process exited with code {process_result.returncode}\n")
            if process_result.stdout and process_result.stderr == None:
                output_str = output_str + (f"No output produced\n")
            output_str = output_str + (f"STDOUT: {process_result.stdout}\nSTDERR: {process_result.stderr}\n")
            return output_str
                
                
        except Exception as e:
            return f"Error: executing Python file: {e}"


    except Exception as e:
        return f"Error validating path: {e}"
    
    