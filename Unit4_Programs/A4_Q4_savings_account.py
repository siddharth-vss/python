# Assignment 4 - Q4
# Parent class Account. Child class SavingsAccount with constructors.

class Account:
    def __init__(self, account_number, account_holder_name):
        self.account_number = account_number
        self.account_holder_name = account_holder_name

class SavingsAccount(Account):
    def __init__(self, account_number, account_holder_name, interest_rate, minimum_balance):
        super().__init__(account_number, account_holder_name)
        self.interest_rate = interest_rate
        self.minimum_balance = minimum_balance

    def display(self):
        print("Account Number:", self.account_number)
        print("Account Holder:", self.account_holder_name)
        print("Interest Rate:", self.interest_rate, "%")
        print("Minimum Balance: Rs.", self.minimum_balance)

sa = SavingsAccount("SBI00123456", "Rahul Sharma", 4.5, 1000)
print("Savings Account Details:")
print("-" * 30)
sa.display()

# -------Output-------
# Savings Account Details:
# Account Number: SBI00123456
# Account Holder: Rahul Sharma
# Interest Rate: 4.5 %
# Minimum Balance: Rs. 1000
