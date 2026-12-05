# Bank Account

# Create a class BankAccount with account holder name and balance.
# Requirements:
#     Create a deposit() method.
#     Create a withdraw() method.
#     Create a display_balance() method.
#     Prevent withdrawal if the balance is insufficient.

class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = 0
        self.deposit(balance)

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return True
        return False

    def withdraw(self, amount):
        if self.__balance >= amount and amount > 0:
            self.__balance -= amount
            return True
        return False

    def display_balance(self):
        return self.__balance

a = BankAccount("Aswin", 2000)

print(a.deposit(100))
print(a.withdraw(2250))
print(a.display_balance())