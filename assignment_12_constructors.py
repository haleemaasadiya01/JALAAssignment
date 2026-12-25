# Assignment 12: Constructors in Python


# 1. Default, one-argument and two-argument behaviour in one __init__
class Box:
    def __init__(self, length=None, width=None):
        if length is None and width is None:
            self.length, self.width = 1, 1          # default constructor
            print("Default constructor used")
        elif width is None:
            self.length, self.width = length, length  # one-argument
            print("One-argument constructor used")
        else:
            self.length, self.width = length, width   # two-argument
            print("Two-argument constructor used")

    def show(self):
        print(f"Box -> length={self.length}, width={self.width}")


Box().show()
Box(5).show()
Box(4, 7).show()


# 2. Calling parent constructor with super()
class Parent:
    def __init__(self, name):
        self.name = name
        print("Parent constructor:", name)


class Child(Parent):
    def __init__(self, name, school):
        super().__init__(name)
        self.school = school
        print("Child constructor:", school)


ch = Child("Ayesha", "JNTUH")
print("Child object:", ch.name, ch.school)


# 3. Access levels by naming convention
class AccessDemo:
    def __init__(self):
        self.public_value = "public"        # public
        self._protected_value = "protected"  # protected (convention)
        self.__private_value = "private"     # private (name mangling)


ad = AccessDemo()
print("\nPublic   :", ad.public_value)
print("Protected:", ad._protected_value, "(accessible, but should not be used outside)")
try:
    print(ad.__private_value)
except AttributeError as e:
    print("Private  : blocked ->", e)
print("Private via mangled name:", ad._AccessDemo__private_value)


# 4. Attributes of an object
class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages


bk = Book("Python Notes", 120)
print("\nAttributes:", vars(bk))


# 5. __str__ override
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Person(name={self.name}, age={self.age})"


print(Person("Zara", 22))


# 6. Constructor with *args
class Collection:
    def __init__(self, *args):
        self.items = list(args)


col = Collection(1, "two", 3.0)
print("\nStored items:", col.items)


# 7. Employee with name, id, salary
class Employee:
    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary

    def __str__(self):
        return f"{self.emp_id} | {self.name} | Rs. {self.salary}"


staff = [Employee("Ravi", 1, 50000), Employee("Meena", 2, 62000), Employee("Kiran", 3, 58000)]
print()
for e in staff:
    print(e)
