class A:
    def __init__(self,a=0,b=1):
        self.a=a
        self.b=b
    def isprime(self):
        for i in range(2,self.b):
            if self.b%i==0:
                return False
        return True
    def m1(self):
        if self.a%2==0 and self.isprime():
            return True
        return False
l=[A(2,5),A(3,6),A(4,7),A(5,8)]
fl=[]
for i in l:
    if i.m1():
        fl.append(i)
print(fl)


