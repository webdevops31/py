#40
class BankAccount:
    def init(self, amount=0):
        self.amount = amount
    def deposit(self, money):
        try:
            if money <= 0:
                print("Exception: Invalid deposit amount!")
            else:
                self.amount += money
        except:
            print("Exception occurred in deposit!")
    def withdraw(self, money):
        try:
            if money > self.amount:
                print("Exception: Insufficient balance!")
            else:
                self.amount -= money
        except:
            print("Exception occurred in withdraw!")
    def balance(self):
        return self.amount
# --- Using the class ---
try:
    acc = BankAccount(500)
    acc.deposit(200)
    acc.withdraw(100)
    print("Balance:", acc.balance())
    acc.withdraw(1000)   # not enough balance
    acc.deposit(-50)     # invalid amount
except:
    print("Some exception occurred!")
