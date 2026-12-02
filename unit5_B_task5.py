
class Addition:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def __add__(self, other):
        return Addition(self.a + other.a,
                        self.b + other.b)

    def display(self):
        print("A =", self.a)
        print("B =", self.b)

obj1 = Addition(10, 20)
obj2 = Addition(30, 40)

obj3 = obj1 + obj2

obj3.display()