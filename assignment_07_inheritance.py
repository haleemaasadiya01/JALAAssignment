# Assignment 7: Inheritance & Polymorphism in Python


class A:
    def __init__(self):
        print("Constructor of A runs")
        self.name = "from A"

    def a_method_one(self):
        return "A specific method one"

    def a_method_two(self):
        return "A specific method two"

    def common(self):
        return "common() in A"


class B(A):
    def __init__(self):
        super().__init__()
        print("Constructor of B runs")
        self.name = "from B"

    def b_method_one(self):
        return "B specific method one"

    def b_method_two(self):
        return "B specific method two"

    def common(self):
        # Q5: call the parent version with super() and extend it
        return super().common() + " -> extended in B"


class C(B):
    def __init__(self):
        super().__init__()
        print("Constructor of C runs")
        self.name = "from C"

    def c_method_one(self):
        return "C specific method one"

    def c_method_two(self):
        return "C specific method two"

    def common(self):
        return super().common() + " -> extended in C"


# 3. Driver code
print("== Creating objects (Q7: watch constructor order) ==")
obj_a = A()
print()
obj_b = B()
print()
obj_c = C()

print("\n== Specific methods ==")
print(obj_a.a_method_one(), "|", obj_a.a_method_two())
print(obj_b.b_method_one(), "|", obj_b.b_method_two())
print(obj_c.c_method_one(), "|", obj_c.c_method_two())

print("\n== Overridden common method ==")
print("A:", obj_a.common())
print("B:", obj_b.common())
print("C:", obj_c.common())

# 4. Superclass reference (runtime polymorphism)
print("\n== Superclass reference ==")
ref = A()
for ref in [obj_b, obj_c]:
    print(type(ref).__name__, "->", ref.common())

# 6. Instance variable behaviour
# All three constructors set self.name; the object keeps the value assigned last.
print("\n== Instance variable through objects and superclass reference ==")
print("obj_a.name:", obj_a.name)
print("obj_b.name:", obj_b.name)
print("obj_c.name:", obj_c.name)
ref = obj_c
print("Through an A reference pointing at obj_c:", ref.name)

# 8. Real-world example
print("\n== Vehicle hierarchy ==")


class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def start_engine(self):
        return f"{self.brand}: generic engine starts"


class Car(Vehicle):
    def start_engine(self):
        return f"{self.brand}: petrol engine roars to life"


class ElectricCar(Car):
    def start_engine(self):
        return f"{self.brand}: silent electric motor powers on"


for v in [Vehicle("Generic"), Car("Maruti"), ElectricCar("Tesla")]:
    print(v.start_engine())
