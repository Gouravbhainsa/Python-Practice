class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def show_balance(self):
        return self.__balance

bankaccount1 = BankAccount(5000)
print("Balance:",bankaccount1.show_balance())
        