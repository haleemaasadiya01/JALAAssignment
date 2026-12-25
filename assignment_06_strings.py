# Assignment 6: Strings in Python
import re


# 1. Different ways to create strings
single = 'Single quotes'
double = "Double quotes"
triple_single = '''Triple single quotes'''
triple_double = """Triple double quotes"""
for s in [single, double, triple_single, triple_double]:
    print(s)

# 2. Concatenation
first = "Bright"
second = "Career"
print("Concatenated:", first + " " + second)

# 3. Length
print("Length of 'Python':", len("Python"))

# 4. Substring with slicing
text = "Programming"
print("Slice [0:6]:", text[0:6])
print("Slice [3:]:", text[3:])

# 5. find() and index()
sentence = "Learn Python the easy way"
pos = sentence.find("Python")
print("find() position of 'Python':", pos)
print("find() for 'Java':", sentence.find("Java"))
try:
    print("index() position of 'Python':", sentence.index("Python"))
    print("index() position of 'Java':", sentence.index("Java"))
except ValueError:
    print("index(): substring not found, handled with ValueError")

# 6. Comparison
a, b = "apple", "apple"
print("a == b:", a == b)
print("a != b:", a != b)

# 7. startswith and endswith
filename = "report_2026.pdf"
print("Starts with 'report':", filename.startswith("report"))
print("Ends with '.pdf':", filename.endswith(".pdf"))

# 8. Lexicographical comparison
s1, s2 = "banana", "apple"
if s1 > s2:
    print(s1, "is greater than", s2)
elif s1 < s2:
    print(s1, "is smaller than", s2)
else:
    print("Both strings are equal")

# 9. strip()
padded = "   hello world   "
print("After strip():", "'" + padded.strip() + "'")

# 10. replace()
print("replace():", "I like cats".replace("cats", "dogs"))

# 11. split()
print("split():", "red,green,blue".split(","))

# Section 5: Type conversion
# 12. int to string
num = 100
as_text = str(num)
print("Value:", as_text, "| Type:", type(as_text))

# 13. Upper and lower case
mixed = "Python Programming"
print("Upper:", mixed.upper())
print("Lower:", mixed.lower())

# 14. re module pattern matching
email_pattern = r"^[\w.+-]+@[\w-]+\.[\w.]+$"
for value in ["test@mail.com", "12345", "not-an-email"]:
    is_email = re.match(email_pattern, value) is not None
    is_digits = re.fullmatch(r"\d+", value) is not None
    print(f"{value!r} -> valid email: {is_email}, only digits: {is_digits}")

# 15. Count vowels and consonants
word = "Programming Language"
vowels = 0
consonants = 0
for ch in word.lower():
    if ch.isalpha():
        if ch in "aeiou":
            vowels += 1
        else:
            consonants += 1
print("Vowels:", vowels, "| Consonants:", consonants)

# 16. Reverse with slicing
print("Reversed:", "Python"[::-1])
