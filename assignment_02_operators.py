# Assignment 2: Operators in Python


# 1. Basic arithmetic
def arithmetic(a, b):
    print("Addition       :", a + b)
    print("Subtraction    :", a - b)
    print("Multiplication :", a * b)
    if b != 0:
        print("Division       :", a / b)
    else:
        print("Division       : cannot divide by zero")


# 2. Simulating increment and decrement (Python has no ++ or --)
def increment_decrement(num):
    print("Original value      :", num)
    num += 1
    print("After num += 1      :", num)
    num -= 1
    print("After num -= 1      :", num)
    return num


# 3. Check if two numbers are equal
def check_equal(a, b):
    if a == b:
        print(a, "and", b, "are equal.")
    else:
        print(a, "and", b, "are not equal.")


# 4. Relational operators
def relational(a, b):
    print(f"{a} < {b}  : {a < b}")
    print(f"{a} <= {b} : {a <= b}")
    print(f"{a} > {b}  : {a > b}")
    print(f"{a} >= {b} : {a >= b}")


# 5. Smaller and larger number
def smaller_larger(a, b):
    print("Smaller number:", min(a, b))
    print("Larger number :", max(a, b))


# 6. Largest among three using comparison operators
def largest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    return c


# 7. Operator-based calculator
def calculator(a, op, b):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            return "Error: division by zero"
        return a / b
    return "Error: unknown operator"


if __name__ == "__main__":
    x = float(input("Enter first number: "))
    y = float(input("Enter second number: "))

    print("\n-- Arithmetic --")
    arithmetic(x, y)

    print("\n-- Increment / decrement --")
    increment_decrement(x)

    print("\n-- Equality --")
    check_equal(x, y)

    print("\n-- Relational --")
    relational(x, y)

    print("\n-- Smaller and larger --")
    smaller_larger(x, y)

    print("\n-- Largest of three --")
    z = float(input("Enter a third number: "))
    print("Largest is:", largest_of_three(x, y, z))

    print("\n-- Calculator --")
    op = input("Enter operator (+, -, *, /): ")
    print("Result:", calculator(x, op, y))
