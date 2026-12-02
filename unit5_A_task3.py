class Student:
    college = "NRIIT"

    # Instance method
    def display(self):
        print("Name:", self.name)

    # Class method
    @classmethod
    def show_college(cls):
        print("College:", cls.college)

    # Static method
    @staticmethod
    def greet():
        print("Welcome to Python")


s1 = Student()
s1.name = "Omkar"

# Calling methods
s1.display()
Student.show_college()
Student.greet()