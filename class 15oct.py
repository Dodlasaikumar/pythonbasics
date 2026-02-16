class A:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def __add__(self,o2):
        return self.x + o2.y
    def __repr__(self):
        return f"This object has the value x as {self.x},y as {self.y}"

obj = A(1,2)
print(obj)
obj2 = A(3,4)
print(obj2)
