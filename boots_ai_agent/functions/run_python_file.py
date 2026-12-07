import os
import subprocess


def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    # Path Verification
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        
        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path} does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path} is not a Python file'
        
        # Subprocess
        try:
            command = ["python", abs_file_path]
            command.extend(args)
            # equivalent to command[len(command):] = args
            process_result = subprocess.CompletedProcess
            subprocess.run(command,check=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=30, env=abs_working_dir)
            
            print(process_result)
            output_str = ""
            if process_result.returncode != 0:
                output_str.add(f"Process exited with code {process_result.returncode}\n")
            if isinstance(process_result.stdout, None) and isinstance(process_result.stderr, None):
                output_str.add(f"No output produced\n")
            else:
                output_str.add(f"STDOUT: {process_result.stdout}\n")
                output_str.add(f"STDERR: {process_result.stderr}\n")
            return output_str
                
                
        #except subprocess.CalledProcessError as e:
            #return f"Error: Subprocess runtime error: {e}"
        except Exception as e:
            return f"Error: executing Python file: {e}"


    except Exception as e:
        return f"Error validating path: {e}"
    
    