class BankAccount:
    # class variable (shared by all accounts)
    bank_name = "National Bank"

    def __init__(self, n, b):
        # instance variables (unique for each customer)
        self.name = n
        self.balance = b

    # 🧍 Instance Method → works with specific object data
    def deposit(self, amount):
        self.balance += amount
        print(f"Amount Deposited: ₹{amount}")
        print("Updated Balance:", self.balance)

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            print(f"Amount Withdrawn: ₹{amount}")
            print("Remaining Balance:", self.balance)
        else:
            print("❌ Insufficient Balance")

    # 🏦 Class Method → works on class-level data
    @classmethod
    def change_bank_name(cls, new_name):
        cls.bank_name = new_name
        print(f"✅ Bank name changed to: {cls.bank_name}")


    @staticmethod
    def is_valid_amount(amount):
        if amount > 0:
            return True
        else:
            print("❌ Invalid amount entered!")
            return False


# ---------- Usage ----------

# Creating object (instance)
cust_1 = BankAccount("Nandhana", 45000)

# ✅ Using static method before deposit
if BankAccount.is_valid_amount(2000):
    cust_1.deposit(2000)

# ✅ Withdraw
cust_1.withdraw(4000)

# ✅ Using class method to change bank name
BankAccount.change_bank_name("Global Trust Bank")

# Display final details
print(f"\nCustomer Name : {cust_1.name}")
print(f"Balance       : ₹{cust_1.balance}")
print(f"Bank Name     : {BankAccount.bank_name}")
