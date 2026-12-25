# Assignment 15: Dictionaries in Python

# 1. Student ID -> Name
students = {
    101: "Ali",
    102: "Sara",
    103: "Omar",
    104: "Hina",
    105: "Zain",
}

# 1.1 Add new entries
students[106] = "Ayesha"
students[107] = "Bilal"

# 1.2 Update an existing value
students[103] = "Omar Farooq"

# 1.3 Access values
print("Student 104:", students[104])
print("All names:", list(students.values()))

# 1.4 Iterate keys and values
print("\nAll records:")
for sid, name in students.items():
    print(sid, "->", name)

# 1.5 Only keys
print("\nStudent IDs:", list(students.keys()))

# 1.6 Only values
print("Student names:", list(students.values()))

# 1.7 Nested dictionary
details = {
    101: {"name": "abc", "age": 22},
    102: {"name": "xyz", "age": 21},
}

# 1.8 Access nested values
print("\nName of 101:", details[101]["name"])
print("Age of 102:", details[102]["age"])

# 1.9 Delete elements
del students[107]
print("\nAfter del students[107]:", students)
last = students.popitem()
print("After popitem() removed", last, "->", students)
removed = students.pop(105)
print("After pop(105) removed", removed, "->", students)

# 2. Check key existence
check_id = 102
print("\nID", check_id, "exists:", check_id in students)

# 3. Count entries
print("Total students:", len(students))

# 4. Merge two dictionaries
batch_two = {201: "Noor", 202: "Usman"}
merged = {**students, **batch_two}
print("\nMerged:", merged)

# 5. Dictionary comprehension: numbers -> squares
squares = {n: n * n for n in range(1, 6)}
print("Squares:", squares)

# 6. Reverse dictionary: name -> ID
reversed_dict = {name: sid for sid, name in students.items()}
print("Reversed:", reversed_dict)
