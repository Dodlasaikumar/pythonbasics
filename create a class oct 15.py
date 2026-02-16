class A:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def check(self):
        if self.x > self.y:
            return "yes"
        elif self.x < self.y:
            return "No"
        else:
            return "Not Applicable"
    def __eq__(self, o2):
         if self.x == o2.x and self.y != o2.y:
             return True
         else:
                return False
obj = A(10,20)
print(obj.check())
obj2 = A(10,10)
print(obj2.check())
obj3 = A(30,15)
print(obj3.check())

