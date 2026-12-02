class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Creating an object
s1 = Student("Omkar", 18)

# Calling method
s1.display()