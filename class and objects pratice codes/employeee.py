class Employee:
    company_name="sai tech"
    increment=0.3
    def __init__(self,name,sal):
        self.name=name
        self.sal=sal
    def update_salary(self):
        self.sal-self.sal+(self.sal*self.increment)
    @classmethod
    def discomp(cls):
        return cls.company_name
    @classmethod
    def withstr(cls):
        name,sal=str.split("_")
        return cls(name,int(sal))
    @staticmethod
    def m1(sal):
        if sal>5000:
            print("rich guy")
        else:
            print("poor guy")
obj=Employee("saireddy",7000)
obj1=Employee("Ankith",99000)
print(obj.discomp())
obj.update_salary()
print(obj.sal)
obj.m1(obj1.sal)
