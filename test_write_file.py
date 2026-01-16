from functions.write_file import write_file

# Test 1: Overwrite existing file
print("write_file(\"calculator\", \"lorem.txt\", \"wait, this isn't lorem ipsum\")")
result1 = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
print(f"Result: {result1}")
print()

# Test 2: Create new file in subdirectory
print("write_file(\"calculator\", \"pkg/morelorem.txt\", \"lorem ipsum dolor sit amet\")")
result2 = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
print(f"Result: {result2}")
print()

# Test 3: Try to write outside permitted directory
print("write_file(\"calculator\", \"/tmp/temp.txt\", \"this should not be allowed\")")
result3 = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
print(f"Result: {result3}")
