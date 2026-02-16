class Vector:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __add__(self, o2):
            return self.x + o2.x , self.y + o2.y
    def __eq__(self, o3):
        return self.x==o3.x and self.y==o3.y
obj=Vector(2,4)
obj1=Vector(2,7)
print(obj+obj1)
print(obj==obj1)

