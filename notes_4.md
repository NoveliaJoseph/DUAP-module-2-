# Part 4 -- Files and Input/Output

## 4.1 Why File Handling?

Everything a running program holds in variables disappears the moment the program ends -- this is volatile memory. Files give us persistence: data survives across program runs, can be shared between programs, and can be inspected, backed up, or transferred independently of any running process. Every non-trivial application -- logging, configuration, data export, saving user work -- relies on file I/O.

---

## 4.2 Opening Files and File Modes

**Syntax:**
```python
file_object = open(filename, mode)
```

| Mode | Meaning | If file doesn't exist | If file exists |
| :--- | :--- | :--- | :--- |
| `'r'` | Read (text) | raises `FileNotFoundError` | reads from start |
| `'w'` | Write (text) | creates new file | overwrites entirely |
| `'a'` | Append (text) | creates new file | writes are added at the end |
| `'x'` | Exclusive create | creates new file | raises `FileExistsError` |
| `'r+'` | Read + write | raises `FileNotFoundError` | read/write, pointer starts at 0 |
| `'w+'` | Write + read | creates new file | overwrites, then read/write |
| `'a+'` | Append + read | creates new file | read/write, writes always append |
| `'rb'`, `'wb'`, `'ab'` | Same as above, binary mode | -- | -- |

> **Tip:** Add `b` to any mode for binary data (images, executables, pickled objects) where no text decoding/encoding should happen.

```python
import os

# 'w' mode: create/overwrite a text file
with open("notes.txt", "w") as f:
    f.write("Line 1: PG Python Module\n")
    f.write("Line 2: File Handling Section\n")

print("File written.")
print("Exists on disk:", os.path.exists("notes.txt"))
```

**Output:**
```
File written.
Exists on disk: True
```

---

```python
# 'a' mode: append without erasing existing content
with open("notes.txt", "a") as f:
    f.write("Line 3: Appended afterwards\n")

with open("notes.txt", "r") as f:
    print(f.read())
```

**Output:**
```
Line 1: PG Python Module
Line 2: File Handling Section
Line 3: Appended afterwards
```

**Output explanation:** The first cell used `'w'` to create `notes.txt` fresh (any prior content, if it existed, would have been wiped). The second cell used `'a'`, which places the new line after the existing two without touching them -- then reopened in `'r'` mode to display the full, now three-line, content.

> **Common mistake:** Using `'w'` when you meant `'a'`. `'w'` silently destroys existing content with no warning or confirmation -- always double-check the mode before writing to a file that might already hold important data.

---

## 4.3 The Context Manager -- `with open(...)`

Every open file consumes an operating-system resource (a file handle). Forgetting to close a file can leak resources or leave writes un-flushed to disk. The `with` statement guarantees the file is closed automatically -- even if an exception occurs inside the block -- which is why it is the recommended way to handle files in modern Python (over manually calling `.close()`).

**Syntax:**
```python
with open(filename, mode) as f:
    # work with f
    ...
# f is automatically closed here, even if an error occurred above
```

```python
with open("notes.txt", "r") as f:
    content = f.read()
    print("Inside the block, file closed?", f.closed)

print("Outside the block, file closed?", f.closed)   # True -- closed automatically
```

**Output:**
```
Inside the block, file closed? False
Outside the block, file closed? True
```

**Output explanation:** `f.closed` is `False` while we're still inside the `with` block, and automatically flips to `True` the instant we leave it -- regardless of whether the block finished normally or raised an exception. This is strictly safer than manual `f = open(...); ...; f.close()`, where an exception between `open()` and `close()` would leave the file handle open.

> **Best practice:** Always prefer `with open(...) as f:` over manual `open()`/`close()` pairs.

---

## 4.4 Reading Files -- `read()`, `readline()`, `readlines()`

```python
with open("notes.txt", "r") as f:
    whole = f.read()          # entire file as a single string
print(repr(whole))
print("---")

with open("notes.txt", "r") as f:
    first_line = f.readline() # just the next line, including '\n'
    second_line = f.readline()
print(repr(first_line))
print(repr(second_line))
print("---")

with open("notes.txt", "r") as f:
    all_lines = f.readlines() # list of every line (each keeps its '\n')
print(all_lines)
```

**Output:**
```
'Line 1: PG Python Module\nLine 2: File Handling Section\nLine 3: Appended afterwards\n'
---
'Line 1: PG Python Module\n'
'Line 2: File Handling Section\n'
---
['Line 1: PG Python Module\n', 'Line 2: File Handling Section\n', 'Line 3: Appended afterwards\n']
```

**Output explanation:** `read()` returns the entire file as one string (note the embedded `\n` characters). `readline()` advances the internal file pointer one line at a time -- calling it twice returns the first, then the second, line. `readlines()` returns a list where each element is one line, which is convenient for `for line in f.readlines():` style iteration (though in practice, `for line in f:` directly iterating over the file object is more memory-efficient for large files, since it doesn't build the whole list at once).

---

## 4.5 The File Pointer -- `seek()` and `tell()`

Every open file maintains an internal file pointer marking the current read/write position (as a byte offset). `tell()` reports the pointer's current position; `seek(offset)` moves it.

```python
with open("notes.txt", "r") as f:
    print("Start position:", f.tell())
    print("Read:", repr(f.read(6)))
    print("Position now:", f.tell())
    f.seek(0)
    print("After seek(0):", f.tell())
    print("Re-read from start:", repr(f.read(6)))
```

**Output:**
```
Start position: 0
Read: 'Line 1'
Position now: 6
After seek(0): 0
Re-read from start: 'Line 1'
```

**Output explanation:** `read(6)` consumes exactly six characters and advances `tell()` to 6. `seek(0)` resets the pointer back to the very start of the file, so the subsequent `read(6)` returns the same six characters again. `seek()`/`tell()` are essential when you need random access -- e.g., re-reading a header, or jumping to a known byte offset -- rather than always reading sequentially from the top.
