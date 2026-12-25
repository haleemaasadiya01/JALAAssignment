# Assignment 14: Exception Handling in Python
import logging

logging.basicConfig(filename="errors.log", level=logging.ERROR,
                    format="%(asctime)s - %(levelname)s - %(message)s")


# 1. Causes an unhandled error (uncomment the last line to see the traceback)
def unhandled_division():
    return 10 / 0


# 5. Function that always raises, to be handled by the caller
def always_raises():
    raise RuntimeError("This function always fails")


# 4. Manual raise
def check_age(age):
    if age < 18:
        raise ValueError("Age must be 18 or above")
    return "Access granted"


# 6. Custom exception
class InsufficientBalanceError(Exception):
    pass


def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError(f"Cannot withdraw {amount}, balance is {balance}")
    return balance - amount


# 3. Multiple except blocks with user input
def safe_divide():
    try:
        a = int(input("Enter numerator: "))
        b = int(input("Enter denominator: "))
        print("Result:", a / b)
    except ZeroDivisionError:
        print("Cannot divide by zero")
        logging.error("ZeroDivisionError in safe_divide")
    except ValueError:
        print("Please enter whole numbers only")
        logging.error("ValueError in safe_divide")


if __name__ == "__main__":
    # 2. Handle the division error
    try:
        print(10 / 0)
    except ZeroDivisionError:
        print("Q2: caught division by zero gracefully")

    # 3. Multiple except blocks
    print("\nQ3:")
    safe_divide()

    # 4. Manual raise
    print("\nQ4:")
    try:
        print(check_age(15))
    except ValueError as e:
        print("Caught:", e)

    # 5. Function that raises, then handled
    print("\nQ5:")
    try:
        always_raises()
    except RuntimeError as e:
        print("Handled:", e)

    # 6. Custom exception
    print("\nQ6:")
    try:
        withdraw(100, 500)
    except InsufficientBalanceError as e:
        print("Custom error:", e)
        logging.error("InsufficientBalanceError: %s", e)

    # 7. try, except, finally with a file
    print("\nQ7:")
    f = None
    try:
        f = open("sample_for_finally.txt", "w")
        f.write("File written safely\n")
    except OSError as e:
        print("File error:", e)
    finally:
        if f is not None:
            f.close()
            print("File closed in finally block")

    # 8. File not found
    print("\nQ8:")
    try:
        open("this_file_does_not_exist.txt")
    except FileNotFoundError:
        print("File not found, handled")
        logging.error("FileNotFoundError for missing file")

    # 9. Type error
    print("\nQ9:")
    try:
        result = "5" + 3
    except TypeError:
        print("Cannot add a string and an integer")
        logging.error("TypeError: str + int")

    # 10. Attribute error
    print("\nQ10:")
    try:
        "hello".fly()
    except AttributeError:
        print("String has no attribute 'fly'")

    # 11. Index error
    print("\nQ11:")
    try:
        numbers = [1, 2, 3]
        print(numbers[10])
    except IndexError:
        print("Index out of range")

    # 12. else runs only when no exception occurs
    print("\nQ12:")
    try:
        value = int("42")
    except ValueError:
        print("Conversion failed")
    else:
        print("Conversion worked, value is", value)

    # 14. Keep asking until valid data is entered
    print("\nQ14:")
    while True:
        try:
            age = int(input("Enter your age (1-120): "))
            if not 1 <= age <= 120:
                raise ValueError("out of range")
            print("Valid age:", age)
            break
        except ValueError:
            print("Invalid input, try again.")
