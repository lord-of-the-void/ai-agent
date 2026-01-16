from functions.get_file_content import get_file_content

# Test 1: Lorem ipsum file (should truncate)
print("get_file_content(\"calculator\", \"lorem.txt\")")
result1 = get_file_content("calculator", "lorem.txt")
print(f"Content length: {len(result1)} characters")
if "[...File" in result1:
    print("✓ File was properly truncated")
    print("Truncation message:", result1[result1.rfind("[..."):])
else:
    print("✗ File was not truncated as expected")
print()

# Test 2: main.py
print("get_file_content(\"calculator\", \"main.py\")")
result2 = get_file_content("calculator", "main.py")
print(f"Content (length {len(result2)} chars):")
print(result2)
print()

# Test 3: pkg/calculator.py
print("get_file_content(\"calculator\", \"pkg/calculator.py\")")
result3 = get_file_content("calculator", "pkg/calculator.py")
print(f"Content (length {len(result3)} chars):")
print(result3)
print()

# Test 4: /bin/cat (outside permitted directory)
print("get_file_content(\"calculator\", \"/bin/cat\")")
result4 = get_file_content("calculator", "/bin/cat")
print(f"Result: {result4}")
print()

# Test 5: pkg/does_not_exist.py (file doesn't exist)
print("get_file_content(\"calculator\", \"pkg/does_not_exist.py\")")
result5 = get_file_content("calculator", "pkg/does_not_exist.py")
print(f"Result: {result5}")
