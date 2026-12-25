# Assignment 1: Python Basics & Variables

# 1. Print your name
name = "Haleema"
print("My name is", name)

# 2. Comments
# This is a single-line comment. Python skips it when the program runs.
"""
This is a multi-line comment.
It is written inside triple quotes and is also ignored at runtime.
"""
print("\n--- Comments ---")
print("Comments explain what the code does so that other people (and future you) can follow it.")

# 3. Basic data types
print("\n--- Basic data types ---")
int_value = 25
float_value = 7.5
bool_value = True
str_value = "P"  # Python has no char type, so a single-character string is used

for value in [int_value, float_value, bool_value, str_value]:
    print("Value:", value, "| Type:", type(value))

# 4. Local vs global variables
print("\n--- Local vs global ---")
message = "I am global"


def demo_scope():
    message = "I am local"  # local variable with the same name
    print("Inside function  -> local :", message)
    print("Inside function  -> global:", globals()["message"])


def change_global():
    global message
    message = "Changed by the function"


demo_scope()
print("Outside function -> global:", message)
change_global()
print("After change_global -> global:", message)

# 5. Type checking & dynamic typing
print("\n--- Dynamic typing ---")
data = 42
print("Value:", data, "| Type:", type(data))
data = "Forty two"
print("Value:", data, "| Type:", type(data))
data = 42.0
print("Value:", data, "| Type:", type(data))
data = False
print("Value:", data, "| Type:", type(data))

# 6. User input
print("\n--- User input ---")
user_name = input("Enter your name: ")
user_age = int(input("Enter your age: "))
print(f"Hello {user_name}, you are {user_age} years old.")
