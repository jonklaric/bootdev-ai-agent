from functions.get_files_info import get_files_info

print(f"Result for current directory:")
print(get_files_info("calculator", "."))
print(f"Result for \'pkg\' directory:")
print(get_files_info("calculator", "pkg"))
print(f"Result for '/bin' directory:")
print(get_files_info("calculator", "/bin"))
print(f"Result for \'../\' directory:")
print(get_files_info("calculator", "../"))

print(f"Result for main.py:")
print(get_files_info("calculator", "main.py"))
# print(f"Result for \'calculator/lorem.txt\':")
# print(get_files_info("calculator", "lorem.txt"))