class Student:
    def __init__(self):
        self.__age = 18

    # Getter method
    def get_age(self):
        return self.__age

    # Setter method
    def set_age(self, age):
        self.__age = age


s1 = Student()

print("Original Age:", s1.get_age())

s1.set_age(19)

print("Updated Age:", s1.get_age())