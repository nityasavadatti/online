from bank_account import BankAccount

def test_bank_account():
    acc = BankAccount("101", "Nitya", "Savings", 1000)

    acc.deposit(500)
    assert acc.balance == 1500

    acc.withdraw(500)
    assert acc.balance == 1000
