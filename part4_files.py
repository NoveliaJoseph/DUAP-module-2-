import os

# 1. Create a file diary.txt and write three separate diary lines using 'w' mode
with open("diary.txt", "w") as f:
    f.write("Dear Diary, today was a productive coding day.\n")
    f.write("I learned about file handling and polymorphism in Python.\n")
    f.write("The weather was pleasant in the evening.\n")

print("1. Created 'diary.txt' and wrote three lines.")

# 2. Append a fourth line using 'a' mode
with open("diary.txt", "a") as f:
    f.write("Before going to bed, I will review my notes.\n")

print("2. Appended the fourth line.")

# 3. Open it again and print only the second line using readlines() and indexing
with open("diary.txt", "r") as f:
    lines = f.readlines()
    print("\n3. Printing only the second line:")
    # The second line is at index 1
    print(lines[1].rstrip('\n'))

# 4. Use seek()/tell() to print just the first 10 characters of the file, then confirm the pointer position
with open("diary.txt", "r") as f:
    print("\n4. Using seek()/tell() to read 10 characters:")
    
    # Confirm start position
    start_pos = f.tell()
    print(f"Start pointer position: {start_pos}")
    
    # Read first 10 characters
    first_10 = f.read(10)
    print(f"Read: {repr(first_10)}")
    
    # Confirm pointer position after read
    after_read_pos = f.tell()
    print(f"Pointer position after read: {after_read_pos}")
    
    # Seek back to 0
    f.seek(0)
    print(f"Pointer position after seek(0): {f.tell()}")
