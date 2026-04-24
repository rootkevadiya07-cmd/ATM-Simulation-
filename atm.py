
class ATM:
    def __init__(self):
        self.balance = 1000
        self.transactions = []

    def check_balance(self):
        print("Your Balance is:", self.balance)

    def deposit(self):
        amount = float(input("Enter amount to deposit: "))
        if amount > 0:
            self.balance += amount
            self.transactions.append("Deposited: " + str(amount))
            print("Money Deposited Successfully")
        else:
            print("Invalid Amount")

    def withdraw(self):
        amount = float(input("Enter amount to withdraw: "))
        if amount <= self.balance and amount > 0:
            self.balance -= amount
            self.transactions.append("Withdrawn: " + str(amount))
            print("Money Withdrawn Successfully")
        else:
            print("Insufficient Balance or Invalid Amount")

    def statement(self):
        print("\nTransaction History:")
        if len(self.transactions) == 0:
            print("No Transactions Yet")
        else:
            for t in self.transactions:
                print(t)