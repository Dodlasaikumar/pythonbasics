class Employee:
    company = "TCS"
    def __init__(self, name):
        self.name = name
    @classmethod
    def change_company(cls, new_name):
        cls.company = new_name

e1 = Employee("Raju")
e2 = Employee("Saireddy")
Employee.change_company("wipro")
print(e1.company, e2.company)
