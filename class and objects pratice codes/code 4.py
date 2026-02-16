class car:
    wheels=4
    def __init__(self,mileage):
        self.mileage=mileage
    @classmethod
    def change_wheels(cls,new_wheels):
        cls.wheels=new_wheels
    def display(self):
        return self.mileage,self.wheels
obj=car(20)
print(obj.display())
obj.change_wheels(6)
print(obj.display())
