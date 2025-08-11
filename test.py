from functions.run_python import run_python_file

# Test 1: Should print the calculator's usage instructions
print(run_python_file("calculator", "main.py"))

# Test 2: Should run calculator with arguments
print(run_python_file("calculator", "main.py", ["3 + 5"]))

# Test 3: Should run tests.py in calculator dir
print(run_python_file("calculator", "tests.py"))

# Test 4: Attempt to run file outside working directory
print(run_python_file("calculator", "../main.py"))

# Test 5: Attempt to run nonexistent file
print(run_python_file("calculator", "nonexistent.py"))

