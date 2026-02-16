class employee:
    company_name="Tech Corp"
    def __init__(self,name):
        self.name=name
    @classmethod
    def change_company_name(cls,new_name):
        cls.company_name=new_name
obj1=employee("saireddy")
obj2=employee("bobby")
obj3=employee("loki")
obj2.change_company_name("Microsoft")
print(obj1.company_name)
print(obj2.company_name)
print(obj3.company_name)
