class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance  # private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance

account = BankAccount("Saireddy", 5000)
account.deposit(2000)
print("Balance:", account.get_balance())
