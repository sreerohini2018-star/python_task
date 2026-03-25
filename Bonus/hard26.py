#Implement a simple bank system using OOP (deposit, withdraw, balance)
class BankAccount:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited: {amount}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawn: {amount}")
        else:
            print("Insufficient balance")

    def show_balance(self):
        print(f"Balance: {self.balance}")



acc_instance = BankAccount("Alice", 1000)
acc_instance.deposit(500)
acc_instance.withdraw(300)
acc_instance.show_balance()