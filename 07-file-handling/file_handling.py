# Python File Handling Practice
# This example demonstrates basic text-file operations.

file_name = "sample.txt"

# 1. Write content to a file.
# "w" creates the file or replaces its existing content.
with open(file_name, "w", encoding="utf-8") as file:
    file.write("Python File Handling\n")
    file.write("Learning to work with files is useful.\n")

# 2. Read the complete file.
with open(file_name, "r", encoding="utf-8") as file:
    content = file.read()

print("File content:")
print(content)

# 3. Append new content without replacing the existing content.
with open(file_name, "a", encoding="utf-8") as file:
    file.write("This line was added using append mode.\n")

# 4. Read the file one line at a time.
print("Updated file, line by line:")
with open(file_name, "r", encoding="utf-8") as file:
    for line in file:
        print(line, end="")
