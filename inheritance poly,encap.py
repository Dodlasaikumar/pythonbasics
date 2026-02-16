class BankAccount:
    def __init__(self,name):
        self.name=name
        self.__pin=1234
        self._balance=100000
    @property
    def show_atmpin(self):
        return self.__pin
    @property
    def amount(self):
        return self._balance
    @amount.setter
    def amount(self,value):
        self._balance+=value
    def pin_update(self,passcode):
        if passcode=="qwerty":
            self.__pin==pin
        else:
            return "invalid passcode"
class HDFC(BankAccount):
    def __init__(self,name):
        super().__init__(name)
        self.BankName="HDFC PVT LTD"
    def show_balance(self):
        return super().amount

acc1=BankAccount("ganesh")
acc1.amount=123345
print(acc1.amount)


