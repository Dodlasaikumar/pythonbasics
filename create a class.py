class B:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def __eq__(self, o2):
        if isinstance(o2, B):
            return self.x == o2.x
        return False
    def __add__(self, o2):
        if isinstance(o2, B):
            return self.x + o2.x
        return NotImplemented
b1 = B(10, 5)
b2 = B(10, 7)
b3 = B(20, 4)
print(b1 == b2)
print(b1 == b3)
print(b1 + b3)
print(b2 + b3)#