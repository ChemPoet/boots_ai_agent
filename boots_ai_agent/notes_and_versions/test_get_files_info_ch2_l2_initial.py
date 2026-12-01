
from boots_ai_agent.functions.get_files_info_ch2_l3_corrections import get_files_info

# Goal: We need a way to manually debug our new `get_files_info` function!
# Create a new `test_get_files_info.py` file in the root of your project.
# When executed directly `(uv run test_get_files_info.py)` it should run these function calls and print their results:
''' NB!! NB!! NB!! 
    This file is supposed to run the `get_files_info` consecutively, and give us the feedback. 
    The output / formatting for the testing SHOULDN'T be coming from get_files_info!! 
    Unless we are TESTING the output and formatting OF get_files_info!! '''

print(get_files_info("calculator", "."))
print(get_files_info("calculator", "/bin"))
print(get_files_info("calculator", "../"))
print(get_files_info("calculator", "main.py"))