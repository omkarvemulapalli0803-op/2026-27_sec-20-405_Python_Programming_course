class Student:
    # Attributes
    name = "Omkar"
    age = 18

    # Method
    def display(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)


# Creating an object
s1 = Student()

# Accessing attributes
print("Name:", s1.name)
print("Age:", s1.age)

# Accessing method
s1.display()