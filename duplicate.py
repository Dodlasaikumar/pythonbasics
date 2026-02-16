def isprime(x):
    for i in range(2, x):
        if x % i == 0:
            return False
    return True
a=0
b=1
g=int(input("enter the number="))
f=int(input("enter the number="))
for i in range(g,f+1):
    if isprime(i):
        print(a,end=" ")
    c=a+b
    a=b
    b=c