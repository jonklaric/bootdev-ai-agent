from functions.run_python_file import run_python_file

result = run_python_file("calculator", "main.py")
print("main.py", result)
result = run_python_file("calculator", "main.py", ["3 + 5"])
print("main.py", ["3 + 5"], result)
result = run_python_file("calculator", "tests.py")
print( "tests.py", result)
result = run_python_file("calculator", "../main.py")
print("../main.py", result)
result = run_python_file("calculator", "nonexistent.py")
print("nonexistent.py", result)
result = run_python_file("calculator", "lorem.txt")
print("lorem.txt", result)