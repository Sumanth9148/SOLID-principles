class Account:
    def __init__(self, balance):
        self.balance = balance   # data

    def deposit(self, amount):
        self.balance += amount   # behavior related ONLY to balance

    def get_balance(self):
        return self.balance


acc = Account(1000)
acc.deposit(500)
print(acc.get_balance())
