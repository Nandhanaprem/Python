class BankAccount:
    def __init__(self,owner,balance):
        self.owner=owner
        self.balance=balance

    def __add__(self, other):
        new_owner=self.owner+" "+other.owner
        new_balance=self.balance+other.balance
        return new_owner,new_balance
ac1=BankAccount("Ebin",105)
ac2=BankAccount("Abhishek",2004)

print(ac1+ac2)