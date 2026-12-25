# Assignment 9: Abstract Classes in Python
from abc import ABC, abstractmethod


# 1. Abstract class with abstract and normal methods
# 6. Two abstract methods
class Worker(ABC):
    @abstractmethod
    def start_task(self):
        pass

    @abstractmethod
    def finish_task(self):
        pass

    def show_status(self):
        print("Worker is available for a new task")


# 2. Child class implementing all abstract methods
class Developer(Worker):
    def start_task(self):
        print("Developer started coding")

    def finish_task(self):
        print("Developer finished coding")


# 3 & 4. Using the child object
dev = Developer()
dev.show_status()          # inherited non-abstract method
dev.start_task()           # implemented abstract method
dev.finish_task()

# 5. Trying to create the abstract class directly
try:
    w = Worker()
except TypeError as e:
    print("\nError:", e)
    print("Reason: an abstract class with unimplemented abstract methods cannot be instantiated.")


# 7. Real-world example: Shape with area() abstract and display() normal
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    def display(self):
        print(f"{self.__class__.__name__} with area {self.area()}")


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return round(3.14159 * self.radius ** 2, 2)


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


print()
Circle(3).display()
Rectangle(4, 6).display()


# 8. Partial implementation: does not implement area()
class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height


print()
try:
    t = Triangle(3, 4)
except TypeError as e:
    print("Partial subclass cannot be created:", e)
