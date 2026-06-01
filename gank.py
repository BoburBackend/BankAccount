class BankAccount:
    total_accounts = 0  
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        BankAccount.total_accounts += 1
    @classmethod
    def get_total_accounts(cls):
        return cls.total_accounts
    @classmethod
    def create_account(cls, owner):
        return cls(owner)
    def deposit(self, amount):
        self.balance += amount
        print(f"{amount} so'm qo'shildi")
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{amount} so'm yechildi")
        else:
            print("Yetarli mablag' yo'q")
a1 = BankAccount.create_account("Ali")
a2 = BankAccount.create_account("Vali")
a1.deposit(100)
a1.withdraw(30)
a2.deposit(50)
print("Umumiy accountlar:", BankAccount.get_total_accounts())