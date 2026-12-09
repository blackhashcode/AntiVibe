# antivibe-problem: bank-account
#
# Bank Account  (Object-Oriented Programming - Protecting State & Special Methods)
#
# Write a class BankAccount created with an owner and an optional starting
# balance (default 0), stored as attributes owner and balance. deposit(amount)
# adds to the balance and withdraw(amount) subtracts from it. Both raise
# ValueError if amount is not positive, and withdraw also raises ValueError if
# amount is more than the balance. A failed call must leave the balance
# unchanged.
#
# Examples:
#   a = BankAccount('Ann', 100)
#   a.deposit(50)
#   a.balance -> 150
#
#   a = BankAccount('Ann', 100)
#   a.withdraw(500) -> raises ValueError
#
# Plan - before any code, write the steps in plain words:
#   1.
#   2.
#   3.
# If you cannot write the plan, solve example 1 by hand first and note
# what you did. Still stuck? Re-read the lesson, then ask for hint 1.
#
# Write your solution below. No AI, no copy-paste - that is the point.
#   Antivibe: Check My Solution  (Ctrl+Alt+T)    run the tests
#   Antivibe: Get Hint           (Ctrl+Shift+H)  reveal the next hint

class BankAccount:
    def __init__(self,owner,balance = 0):
        self.owner = owner
        self.balance = balance
    def deposit(self, amount):
        if amount <=0:
            raise ValueError
        self.balance = self.balance + amount
    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            raise ValueError
        self.balance = self.balance - amount
     
