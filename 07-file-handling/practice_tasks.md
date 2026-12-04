# Python File Handling: Practice Tasks

Try these exercises in order. Write your own code and test each task before moving to the next one.

## Level 1: Basic Operations

1. Create a text file named `my_notes.txt` and write three lines into it.
2. Open the same file and display all its content using `read()`.
3. Read only the first line using `readline()`.
4. Read all lines using `readlines()` and display the resulting list.

## Level 2: File Modes

5. Create a new file using `x` mode. Try creating it again and observe the error.
6. Write new content using `w` mode. Check what happens to the old content.
7. Add another line using `a` mode. Confirm that the previous content remains.
8. Explain in your own words the difference between `w` and `a`.

## Level 3: Safer File Handling

9. Use `with open(...)` to read and write files.
10. Use `encoding="utf-8"` when opening a text file.
11. Try opening a file that does not exist in read mode. Identify the exception.
12. Handle a missing file with `try` and `except FileNotFoundError`.

## Level 4: Small Practice Challenge

13. Create a simple notes program that:
    - asks the user to enter a note,
    - appends the note to a text file,
    - reads the file,
    - displays all saved notes.

## Self-Check

- [ ] I understand the difference between read, write, append, and create modes.
- [ ] I can use `read()`, `readline()`, and `readlines()`.
- [ ] I know why `with` is useful.
- [ ] I understand why text encoding matters.
- [ ] I can handle a missing-file error.

**Tip:** Do not just copy solutions. Type the code yourself, run it, and observe the result.
