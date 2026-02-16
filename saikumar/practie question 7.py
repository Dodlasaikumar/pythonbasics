# 9Q.Create a class BankAccount with:
# •	class variable bank_name
# •	instance variables holder and balance
# •	instance method deposit(amount)
# •	class method change_bank_name(cls, new_name)
# •	static method validate_amount(amount) → returns True if amount > 0
class BankAccount:
    bank_name='state bank'
    def __init__(self,holder,balance):
        self.holder=holder
        self.balance=balance
    def deposit(self,amount):
        if BankAccount.validate_amount(amount):
            self.balance+=amount
            return True
        return False
    @classmethod
    def change_bank_name(cls,new_name):
        cls.bank_name=new_name
        return cls
    @staticmethod
    def validate_amount(amount):
        return amount>0
acc1=BankAccount('sai',438760)
acc2=BankAccount('bobby',10000)
print(acc1.deposit(acc2.balance))
acc1.deposit(978653)
BankAccount.change_bank_name("HDFC")
print(acc1.balance)
print(acc1.holder,acc1.balance,acc1.bank_name)
print(acc2.holder,acc2.bank_name)
print(acc1.holder)



