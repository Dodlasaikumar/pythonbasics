from abc import ABC, abstractmethod

class  Account(ABC):
    @abstractmethod
    def deposit(self):
        pass
    @abstractmethod
    def withdraw(self):
        pass
    @abstractmethod
    def calculate_intrest(self):
        pass
class saving_Accounts:
    def __init__(self, name):
        self.name = name
        self.type = "Savings"
        self._balance = 0
        self.__pin = 1234
    def deposit(self, amount):
        if self._balance>0:
             self._balance += amount
    def calculate_intrest(self):
        pass
    @property
    def atmpin(self):
        return self.__pin
    @atmpin.setter
    def atmpin(self, value):
        self.__pin = value
class currentAccount:
    def __init__(self, name):
        super().__init__(name)
        self.intrest = 10.00
    def show_balance(self):
        return self._balance
    def deposit(self, amount):
        self._balance = (self._balance + amount) - self.intrest
    def withdraw(self):
        pass
a1 =saving_Accounts("sai")
print(a1.atmpin)
a1.atmpin = 4567
print(a1.atmpin)
a1.deposit(100000)
