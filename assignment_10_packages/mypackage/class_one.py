class ClassOne:
    def __init__(self, label="ClassOne"):
        print("ClassOne constructor runs")
        self.label = label

    def greet(self):
        return f"Hello from {self.label}"
