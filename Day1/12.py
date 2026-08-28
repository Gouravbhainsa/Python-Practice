class BankAccount:

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount = 2000):
        self.balance = self.balance + amount
        print(f"Deposited: {amount}")
        
    def withdraw(self, amount = 1000):
        if amount >= self.balance :
            print("Insufficient Balance .")
        else :
            self.balance = self.balance - amount
            print(f"Withdrawn: {amount}")
            
    def account_details(self):
        print(f"Account Holder: {bankaccount1.account_holder}")
        print(f"Current Balance: {bankaccount1.balance}")

bankaccount1 = BankAccount("Gourav", 5000)
bankaccount1.deposit()
bankaccount1.withdraw()
bankaccount1.account_details()



