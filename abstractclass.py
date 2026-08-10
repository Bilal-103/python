from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class JazzCach(Payment):

    def __init__(self, amount):
        self.amount = amount

    def pay(self, amount):
        print(f"amount u want to pay from  jazzcash is {amount}")


class Bank(Payment):

    def __init__(self, amount):
        self.amount = amount

    def pay(self, amount):
        print(f"amount u want to pay from bank acount is {amount}")


bankAccount = Bank(2300)
jazzCash = JazzCach(20)

bankAccount.pay(5)
jazzCash.pay(10)
# INTERFACE
# ↓
# "Here are methods you MUST provide"

# ABSTRACT CLASS
# ↓
# "Here are methods you MUST provide
# AND here are methods you can REUSE"
