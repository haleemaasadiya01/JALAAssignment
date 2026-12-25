# Assignment 11: File Handling in Python
import os
import time

SAMPLE = "sample.txt"
COPY = "sample_copy.txt"
TIMESTAMP_FILE = "log.txt"

# Create a sample file so the examples always have something to read
with open(SAMPLE, "w") as f:
    f.write("Python file handling is useful.\nSecond line of text here.\nThird line for practice.\n")

# 1. Read a text file in 'r' mode
print("-- Q1: read whole file --")
with open(SAMPLE, "r") as f:
    print(f.read())

# 2. Write user input with 'w' then append with 'a'
print("-- Q2: write and append --")
user_text = input("Type a line to save to file: ")
with open("user_notes.txt", "w") as f:
    f.write(user_text + "\n")
extra = input("Type another line to append: ")
with open("user_notes.txt", "a") as f:
    f.write(extra + "\n")
print("Saved to user_notes.txt")

# 3. read(), readline(), readlines() compared
print("\n-- Q3: read, readline, readlines --")
with open(SAMPLE, "r") as f:
    whole = f.read()
with open(SAMPLE, "r") as f:
    first = f.readline()
with open(SAMPLE, "r") as f:
    all_lines = f.readlines()
print("read()      ->", repr(whole[:30]), "...")
print("readline()  ->", repr(first))
print("readlines() ->", all_lines)
print("Types: read gives", type(whole).__name__, "| readlines gives", type(all_lines).__name__)

# 4 & 5. seek() and fixed-size read
print("\n-- Q4 & Q5: seek and read --")
with open(SAMPLE, "r") as f:
    f.seek(7)
    print("From position 7:", f.read(6))

# 6. Permissions with os.access
print("\n-- Q6: permissions --")
print("Read permission :", os.access(SAMPLE, os.R_OK))
print("Write permission:", os.access(SAMPLE, os.W_OK))

# 7. Count lines, words, characters
print("\n-- Q7: counts --")
with open(SAMPLE, "r") as f:
    content = f.read()
print("Lines     :", content.count("\n"))
print("Words     :", len(content.split()))
print("Characters:", len(content))

# 8. Copy file content
print("\n-- Q8: copy --")
with open(SAMPLE, "r") as src, open(COPY, "w") as dst:
    dst.write(src.read())
print("Copied to", COPY)

# 9. Append with timestamp
print("\n-- Q9: append with timestamp --")
with open(TIMESTAMP_FILE, "a") as f:
    f.write("Entry added at " + time.strftime("%Y-%m-%d %H:%M:%S") + "\n")
print("Timestamp appended to", TIMESTAMP_FILE)
