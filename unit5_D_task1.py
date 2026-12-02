
class Bank:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient Balance")

    def display(self):
        print("Account Holder:", self.name)
        print("Balance:", self.__balance)


class SavingsAccount(Bank):
    def interest(self):
        print("Interest: 5%")


b = SavingsAccount("Omkar", 5000)

b.display()
b.deposit(2000)
b.withdraw(1000)
b.interest()
b.display()
