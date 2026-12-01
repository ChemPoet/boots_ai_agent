
from boots_ai_agent.functions.get_files_info_ch2_l3_corrections import get_files_info

print(get_files_info("calculator", "."))
print(get_files_info("calculator", "/bin"))
print(get_files_info("calculator", "../"))
print(get_files_info("calculator", "main.py"))