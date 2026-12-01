
''' NB!! NB!! NB!! 
    This file is supposed to run the `get_files_info` consecutively, and give us the feedback.
    The output / formatting for the testing SHOULDN'T be coming from get_files_info!!
    Unless we are TESTING the output and formatting OF get_files_info!! '''



import os

# End Goal: function to accept a directory path; return a string representing the contents of that directory
def get_files_info(working_directory: str, directory: str = ".") -> str:
    # The `directory` parameter (where the agent wants to scan) will be treated as a relative path
    # within the `working_directory` (that is set by us)
    abs_working_dir = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
    valid_target_dir = os.path.commonpath([abs_working_dir, target_dir]) == abs_working_dir
    try:
        ###if directory == ".":
        ###    dir_name = "current directory"
        ###else:
        ###    dir_name = directory
        ###list_file_results: str = (f'''Results for {dir_name} ###directory:''')
        ''' ^ Belongs in `test` ^ '''
        
        if valid_target_dir is False:
            invalid_target_result = list_file_results + (f'\n    Error: Cannot list "{directory}" as it is outside the permitted working directory')
            return(invalid_target_result)
        
        '''SOMETHING IS GOING WRONG THAT THE INPUT working_dir IS NOT USED AS THE abs_working_dir FOR THE REST OF THE SCRIPT.
            REVIEW SUBMISSION ch2-l2    -> `test file` should ONLY SUBMIT the functions -- `get file` must do the printout!
                                        -> get `solution files` and take notes on syntax and code layout/usage and logic approach.
                                        
            THEN RETURN TO ch2-l3   -> check variable names -- is each fnx using the right dir_variable?
                                    -> check `if statements` -- are they assessing the correct thing?
                                    -> confirm variable data-type (list/str/nested/etc...) '''
                                    
        if os.path.isdir(directory):
            ### directory should be target_dir!!!
            
            dir_content = os.listdir(target_dir)
            print(dir_content)
            thing_results: list[str] = []
            for thing in dir_content:
                peach = [(f'{thing}: file_size={os.path.getsize(thing)} bytes, is_dir={os.path.isdir(thing)}')]
                thing_results.append(peach)
        ###        print(thing_results)
            ''' ^ Belongs in `test` ^ '''
            
            
            #return(list_file_results + "\n    - " + ("\n    - ").join(thing_results))
        else:
            invalid_dir_result = list_file_results + (f'\n    Error: "{directory}" is not a directory')
            return(invalid_dir_result)
    
    except:
        return Exception('Error: Unknown standard library error')
    
    