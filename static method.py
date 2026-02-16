class A:
    def m1(self,x):
        print(x)
    def m2(self,x):
        self.m1(x)
obj = A()
obj.m2(5)