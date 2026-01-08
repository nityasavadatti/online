class BankAccount:
    def __init__(self, acc_no, holder, acc_type, balance):
        self.acc_no = acc_no
        self.holder = holder
        self.acc_type = acc_type
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Not enough balance!")

    def display(self):
        print("Account Number:", self.acc_no)
        print("Account Holder:", self.holder)
        print("Account Type  :", self.acc_type)
        print("Balance       :", self.balance)


# Example usage
if __name__ == "__main__":
    acc = BankAccount("101", "Nitya", "Savings", 5000)
    acc.display()
    acc.deposit(1000)
    acc.withdraw(2000)
    acc.display()
