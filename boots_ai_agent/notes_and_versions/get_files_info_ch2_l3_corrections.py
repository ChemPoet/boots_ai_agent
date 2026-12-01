import os


def get_files_info(working_directory: str, directory: str = ".") -> str:
    # Path Validation
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
        if os.path.commonpath([abs_working_dir, target_dir]) != abs_working_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        #return f'Success: "{directory}" is within the working directory'
        
        
        # Directory Content
        try:
            dir_content_list = os.listdir(target_dir)
            dir_info_list = []
            ''' SIMPLIFY!! 
            for file_name in os.listdir(target_dir):
            '''
            for item in dir_content_list:
                file_name = item
                file_path = os.path.join(target_dir, file_name)
                file_size = os.path.getsize(file_path)
                is_dir = os.path.isdir(file_path)
                dir_info_list.append(f"- {file_name}: file_size={file_size} bytes, is_dir={is_dir}")
                
            return "\n".join(dir_info_list)
        
        
        except Exception as e:
            return f"Error listing files: {e}"


    except Exception as e:
        return f"Error validating path: {e}"
    


        
        
    '''
os.listdir():       List the contents of a directory

os.path.isdir():    Check if a path points to an existing directory

os.path.getsize():  Get the size of a file (in bytes)

.join():            Join a list of strings together with a given separator
    '''