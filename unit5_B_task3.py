
class Grandfather:
    def show_grandfather(self):
        print("Grandfather: I am the grandfather")

class Father(Grandfather):
    def show_father(self):
        print("Father: I am the father")

class Son(Father):
    def show_son(self):
        print("Son: I am the son")

s = Son()

s.show_grandfather()
s.show_father()
s.show_son()