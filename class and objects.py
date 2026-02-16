class A:
    def __init__(self, x, y):
        self.x =int(x)
        self.y =int(y)
    def square(self):
        self.x = self.x**2
l=[]
for i in range(5):
    l.append(A(input(),input()))
for i in range(5):
    l[i]=l[i].square()
    print(l[i].x)


