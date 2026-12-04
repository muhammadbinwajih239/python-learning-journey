# Python File Handling

This folder contains beginner-friendly Python examples and practice exercises for working with files.

File handling allows a Python program to create, read, write, and update data stored in files. Unlike data kept only in variables while a program is running, file data can remain available after the program closes.

## Topics Covered

- Opening files with `open()`
- Understanding file modes: `r`, `w`, `a`, and `x`
- Reading file content with `read()` and `readline()`
- Reading a file one line at a time
- Writing content with `write()`
- Appending content without replacing existing text
- Using the `with` statement to close files automatically
- Specifying text encoding with UTF-8

## Files in This Folder

| File | Purpose |
| --- | --- |
| [`file_handling.py`](./file_handling.py) | A runnable example of basic file operations |
| [`practice_tasks.md`](./practice_tasks.md) | Exercises to practise the concepts |

## File Modes

| Mode | Purpose |
| --- | --- |
| `r` | Read an existing file. The file must exist. |
| `w` | Write to a file. Creates it if needed, but replaces its existing content. |
| `a` | Append content at the end. Creates the file if it does not exist. |
| `x` | Create a new file. Raises an error if the file already exists. |

**Important:** Choose the file mode carefully. Using `w` on an existing file replaces its content. Use `a` when you want to add content without removing what is already there.

## Useful Reading and Writing Methods

- `read()` reads the file's content.
- `readline()` reads one line.
- `readlines()` returns the lines as a list.
- `write()` writes a string to a file. It does not add a new line automatically.
- `writelines()` writes multiple strings, but it also does not add new-line characters automatically.

## Why Use `with`?

The `with` statement is the recommended way to work with files in normal Python code. It closes the file automatically when the indented block finishes, including when an error occurs.

For text files, specifying `encoding="utf-8"` helps Python read and write text consistently.

## How to Run the Example

1. Open this repository in Visual Studio Code.
2. Open a terminal in this folder.
3. Run:

```bash
python file_handling.py
```

On Windows, use `py file_handling.py` if your system uses the `py` command.

The example creates a file named `sample.txt` in the same folder. Running the program again starts by writing fresh content to that sample file, so its previous content is replaced at that step.

## Practice

Open [`practice_tasks.md`](./practice_tasks.md) and try the exercises yourself. Try to write your own solution before looking up an example.

---

**Learning by doing and improving step by step.**
