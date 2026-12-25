# Assignment 3: Loops & Control Flow in Python


# 1. Print a message 10 times with a for loop
def print_message_ten_times():
    for _ in range(10):
        print("Bright IT Career")


# 2. Numbers 1 to 20 with a while loop
def print_1_to_20():
    i = 1
    while i <= 20:
        print(i, end=" ")
        i += 1
    print()


# 3. Equal and not equal check
def equal_not_equal(a, b):
    if a == b:
        print("The numbers are equal")
    if a != b:
        print("The numbers are not equal")


# 4. Odd and even numbers from 1 to 50
def odd_even_1_to_50():
    evens = []
    odds = []
    for n in range(1, 51):
        if n % 2 == 0:
            evens.append(n)
        else:
            odds.append(n)
    print("Even numbers:", evens)
    print("Odd numbers :", odds)


# 5. Largest among three
def largest_of_three(a, b, c):
    largest = a
    if b > largest:
        largest = b
    if c > largest:
        largest = c
    return largest


# 6. Even numbers between 10 and 20 using while
def even_10_to_20():
    n = 10
    while n <= 20:
        if n % 2 == 0:
            print(n, end=" ")
        n += 1
    print()


# 7. Armstrong number (sum of digits raised to the number of digits equals the number)
def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    total = 0
    for d in digits:
        total += int(d) ** power
    return total == n


# 8. Prime check
def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


# 9. Palindrome check (reverse the digits and compare)
def is_palindrome(n):
    original = n
    reverse = 0
    while n > 0:
        reverse = reverse * 10 + n % 10
        n //= 10
    return original == reverse


# 10. Even or odd using conditions
def even_or_odd(n):
    if n % 2 == 0:
        return "Even"
    return "Odd"


# 11. Gender identification
def gender(code):
    if code == "M":
        return "Male"
    elif code == "F":
        return "Female"
    return "Invalid Input"


# 12. Multiplication table
def multiplication_table(n):
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")


# 13. Count digits with a loop
def count_digits(n):
    n = abs(n)
    if n == 0:
        return 1
    count = 0
    while n > 0:
        n //= 10
        count += 1
    return count


if __name__ == "__main__":
    print("-- Q1 --")
    print_message_ten_times()

    print("-- Q2 --")
    print_1_to_20()

    print("-- Q3 --")
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    equal_not_equal(a, b)

    print("-- Q4 --")
    odd_even_1_to_50()

    print("-- Q5 --")
    print("Largest:", largest_of_three(a, b, 17))

    print("-- Q6 --")
    even_10_to_20()

    print("-- Q7 to Q10 --")
    n = int(input("Enter a number: "))
    print("Armstrong:", is_armstrong(n))
    print("Prime:", is_prime(n))
    print("Palindrome:", is_palindrome(n))
    print("Even or odd:", even_or_odd(n))

    print("-- Q11 --")
    print(gender(input("Enter M or F: ").upper()))

    print("-- Q12 --")
    multiplication_table(n)

    print("-- Q13 --")
    print("Digits in", n, "=", count_digits(n))
