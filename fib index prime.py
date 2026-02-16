def isprime(x):
    if x < 2:
        return False
    for i in range(2, x):
        if x % i == 0:
            return False
    return True
a=0
b=1
d=int(input("enter the prime number="))
e=int(input("enter the prime number="))
for i in range(d,e+1):
    if isprime(i):
        print(a,end=" ")
    c=a+b
    a=b
    b=cprint
