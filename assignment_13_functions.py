# Assignment 13: Functions & Flexible Arguments in Python


# 1. Function with parameters
def add_two(a, b):
    return a + b


# 2. Default parameter
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"


# 3. Keyword arguments
def profile(name, age, city):
    return f"{name} is {age} years old and lives in {city}"


# 4. *args
def sum_all(*numbers):
    total = 0
    for n in numbers:
        total += n
    return total


# 5. **kwargs
def show_details(**details):
    for key, value in details.items():
        print(f"{key.capitalize():10}: {value}")


# 6. Flexible function
def handle_input(value):
    if isinstance(value, (int, float)):
        print("Square:", value * value)
    elif isinstance(value, str):
        print("Uppercase:", value.upper())
    else:
        print("Unsupported type")


# 7. Advanced function: default, *args, **kwargs
def total_price(base_price, *extra_items, discount=0, **options):
    total = base_price + sum(extra_items)
    total = total - total * discount / 100
    if options.get("tax"):
        total += total * options["tax"] / 100
    return round(total, 2)


# 8. Lambda functions
add_lambda = lambda a, b: a + b
square_lambda = lambda x: x * x

# 9. map
nums = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x * x, nums))

# 10. filter
evens = list(filter(lambda x: x % 2 == 0, nums))

if __name__ == "__main__":
    print("Sum of two:", add_two(4, 9))
    print(greet("Haleema"))
    print(greet("Haleema", "Welcome"))
    print(profile(city="Hyderabad", name="Haleema", age=21))
    print(profile(age=21, city="Hyderabad", name="Haleema"))
    print("Sum of many:", sum_all(1, 2, 3, 4, 5))
    show_details(name="Haleema", course="B.Tech CSE", year=3)
    handle_input(7)
    handle_input("python")
    print("Total price:", total_price(100, 20, 30, discount=10, tax=5))
    print("Add lambda:", add_lambda(3, 8))
    print("Square lambda:", square_lambda(6))
    print("Squares with map:", squares)
    print("Evens with filter:", evens)
