from functions.run_python_file import run_python_file

# Test 1: Run main.py without arguments
print("run_python_file(\"calculator\", \"main.py\")")
result1 = run_python_file("calculator", "main.py")
print(f"Result:\n{result1}")
print()

# Test 2: Run main.py with arguments
print("run_python_file(\"calculator\", \"main.py\", [\"3 + 5\"])")
result2 = run_python_file("calculator", "main.py", ["3 + 5"])
print(f"Result:\n{result2}")
print()

# Test 3: Run tests.py
print("run_python_file(\"calculator\", \"tests.py\")")
result3 = run_python_file("calculator", "tests.py")
print(f"Result:\n{result3}")
print()

# Test 4: Try to run file outside permitted directory
print("run_python_file(\"calculator\", \"../main.py\")")
result4 = run_python_file("calculator", "../main.py")
print(f"Result: {result4}")
print()

# Test 5: Try to run nonexistent file
print("run_python_file(\"calculator\", \"nonexistent.py\")")
result5 = run_python_file("calculator", "nonexistent.py")
print(f"Result: {result5}")
print()

# Test 6: Try to run non-Python file
print("run_python_file(\"calculator\", \"lorem.txt\")")
result6 = run_python_file("calculator", "lorem.txt")
print(f"Result: {result6}")
