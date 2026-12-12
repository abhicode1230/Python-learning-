class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print(f"Rs. {amount} deposited! New Balance: Rs. {self.balance}")

    def check_balance(self):
        print(f"Account Holder: {self.owner} | Available Balance: Rs. {self.balance}")

# Testing the BankAccount Class
acc = BankAccount("Abhishek", 5000)
acc.check_balance()
acc.deposit(2500)