class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def diposit_amount(self, amount):
        self.__balance = self.__balance + amount
        print(f"Diposited: {amount}")

    def withdraw_amount(self, amount):
        self.__balance = self.__balance - amount
        print(f"Withdrawn:",amount)
        print(f"Current Balance: {self.__balance}")

BankAccount1 =BankAccount(5000)
BankAccount1.diposit_amount(1000)
BankAccount1.withdraw_amount(3000)