class Loan:
    compound_intrest_rate=0.56
    def __init__(self,salary,browser_name,principal):
        self.browser_name=browser_name
        self.principal=principal
        self.salary=salary
    def total_payable_amount(self):
        total=self.principal+(self.principal*self.compound_intrest_rate)
        return total
    @classmethod
    def update_intrest_rate(cls,new_intrest_rate):
        cls.update_intrest_rate=new_intrest_rate
    @staticmethod
    def check_loan_eligibility(salary):
        if salary>=50000:
            return "eligible for loan"
        return "Not eligible for loan"
obj1=Loan("saireddy",'2000',100000)
print(obj1.total_payable_amount())
Loan.update_intrest_rate(0.05)
print(obj1.total_payable_amount())


