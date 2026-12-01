
import os

# End Goal: function to accept a directory path; return a string representing the contents of that directory
def get_files_info(working_directory: str, directory: str = ".") -> str:
    # The `directory` parameter (where the agent wants to scan) will be treated as a relative path
    # within the `working_directory` (that is set by us)
    abs_working_dir = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
    valid_target_dir = os.path.commonpath([abs_working_dir, target_dir]) == abs_working_dir
    try:    
        if valid_target_dir is False:
            return IndexError(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        
        if os.path.isdir(directory):
            return (f'Success: "{directory}" is within the working directory')
        
        else:
            return ValueError(f'Error: "{directory}" is not a directory')
    
    except:
        return Exception('Unknown standard library error')
    
''' NB!! NB!! NB!! 
    This file is supposed to run the `get_files_info` consecutively, and give us the feedback.
    The output / formatting for the testing SHOULDN'T be coming from get_files_info!!
    Unless we are TESTING the output and formatting OF get_files_info!! '''
