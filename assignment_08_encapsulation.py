# Assignment 8: Encapsulation & Data Control in Python


# 1 & 2. Student with set/get methods and validation
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = None
        self.set_age(age)

    def set_name(self, name):
        self.name = name

    def get_name(self):
        return self.name

    def set_age(self, age):
        if age > 0:
            self._age = age
        else:
            print("Error: age must be greater than 0")

    def get_age(self):
        return self._age


s = Student("Ali", 20)
print("Name:", s.get_name(), "| Age:", s.get_age())
s.set_age(-5)
print("Age after invalid update:", s.get_age())


# 3. Same class rewritten with @property and @setter
class StudentProp:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value > 0:
            self._age = value
        else:
            print("Error: age must be greater than 0")


sp = StudentProp("Sara", 19)
print("\nStudentProp age:", sp.age)
sp.age = 0
print("Age after invalid set:", sp.age)
sp.age = 25
print("Age after valid set:", sp.age)


# 4. Read-only property
class Employee:
    def __init__(self, emp_id, name):
        self._id = emp_id
        self.name = name

    @property
    def id(self):
        return self._id


emp = Employee(101, "Hina")
print("\nEmployee id:", emp.id)
try:
    emp.id = 202
except AttributeError:
    print("Cannot change id: it is read-only")


# 5. Bank account with rules
class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive")
            return
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive")
        elif amount > self._balance:
            print("Insufficient balance. Withdrawal rejected.")
        else:
            self._balance -= amount


acc = BankAccount("Haleema", 500)
acc.deposit(200)
acc.withdraw(100)
acc.withdraw(10000)
print("\nAccount holder:", acc.account_holder, "| Balance:", acc.balance)


# 6. Internal variables (prefix with _)
class Config:
    def __init__(self):
        self._secret_mode = True
        self.public_name = "visible"


cfg = Config()
print("\nPublic attribute:", cfg.public_name)
print("Internal attribute still accessible:", cfg._secret_mode)


# 7. Computed property
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    @property
    def area(self):
        return self.length * self.width


rect = Rectangle(5, 4)
print("\nRectangle area:", rect.area)


# 8. Password validation
class PasswordValidator:
    def __init__(self):
        self._password = None

    def set_password(self, pwd):
        has_digit = any(ch.isdigit() for ch in pwd)
        if len(pwd) >= 8 and has_digit:
            self._password = pwd
            print("Password accepted")
            return True
        print("Password rejected: needs at least 8 characters and one number")
        return False


pv = PasswordValidator()
pv.set_password("short1")
pv.set_password("longenough")
pv.set_password("secure123")
