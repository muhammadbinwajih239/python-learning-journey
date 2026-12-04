# Python File Handling

# 1. Write mode (w): create a file and write data into it.
# Note: If the file already exists, w mode replaces its old content.
file = open("student_notes.txt", "w")
file.write("This is the first line.\n")
file.write("This is the second line.\n")
file.write("This is the third line.\n")
file.close()


# 2. Read mode (r) with read(): read the complete file.
file = open("student_notes.txt", "r")
print("Complete file content:")
print(file.read())
file.close()


# 3. Read mode (r) with readline(): read only the first line.
file = open("student_notes.txt", "r")
print("First line:")
print(file.readline())
file.close()


# 4. Use a loop to print the file one line at a time.
file = open("student_notes.txt", "r")
print("Printing one line at a time:")
for line in file:
    print(line, end="")
file.close()


# 5. Append mode (a): add new content without removing old content.
file = open("student_notes.txt", "a")
file.write("This line was added using append mode.\n")
file.close()

# Read the file again to check the appended line.
file = open("student_notes.txt", "r")
print("File content after append:")
print(file.read())
file.close()


# 6. try/except: handle the error if a file does not exist.
try:
    file = open("missing_file.txt", "r")
    print(file.read())
    file.close()
except FileNotFoundError:
    print("Error: The file does not exist.")
