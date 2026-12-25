# Q7: relative import of a class from a sibling module inside the package
from .class_one import ClassOne


class ClassTwo:
    def __init__(self, value=42):
        print("ClassTwo constructor runs")
        self.value = value

    def compute(self):
        return self.value * 2

    def use_class_one(self):
        helper = ClassOne("helper inside ClassTwo")
        return helper.greet()
