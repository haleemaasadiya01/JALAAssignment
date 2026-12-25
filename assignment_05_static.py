# Assignment 5: Class Variables in Python


# 1 & 2. Define and access a class variable
class Demo:
    class_var = 10


print("Via class name:", Demo.class_var)
obj = Demo()
print("Via object    :", obj.class_var)

# 3. Modify a class variable via an instance
# Assigning through an instance creates a NEW instance variable that hides the class variable.
obj.class_var = 50
print("\nAfter obj.class_var = 50")
print("Via instance:", obj.class_var)
print("Via class   :", Demo.class_var)

# 4. Modify a class variable via the class name
Demo.class_var = 99
other = Demo()
print("\nAfter Demo.class_var = 99")
print("Via class       :", Demo.class_var)
print("Via first object:", obj.class_var, "(still its own instance copy)")
print("Via new object  :", other.class_var)

# 5. Class variable vs instance variable
class Car:
    wheels = 4  # class variable, shared

    def __init__(self, brand):
        self.brand = brand  # instance variable, one per object


c1 = Car("Toyota")
c2 = Car("Honda")
print("\nClass variable shared:", c1.wheels, c2.wheels, Car.wheels)
print("Instance variables   :", c1.brand, c2.brand)
Car.wheels = 6
print("After changing class variable, wheels for both:", c1.wheels, c2.wheels)


# 6. Shared counter
class Student:
    count = 0

    def __init__(self, name):
        self.name = name
        Student.count += 1


s1 = Student("Ali")
s2 = Student("Sara")
s3 = Student("Omar")
print("\nTotal students created:", Student.count)


# 7. Configuration setting
class AppConfig:
    course_name = "Python Basics"


a = AppConfig()
b = AppConfig()
print("\nCourse from instance a:", a.course_name)
AppConfig.course_name = "Advanced Python"
print("Course from instance b after class update:", b.course_name)
