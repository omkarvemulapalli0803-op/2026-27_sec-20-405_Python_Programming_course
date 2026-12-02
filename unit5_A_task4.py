class Student:
    def __init__(self):
        self._name = "Omkar"       # Protected attribute
        self.__age = 18            # Private attribute

    def display(self):
        print("Name:", self._name)
        print("Age:", self.__age)


s1 = Student()
s1.display()

# Accessing protected attribute
print("Protected:", s1._name)

# Accessing private attribute (direct access is restricted)
# print(s1.__age)