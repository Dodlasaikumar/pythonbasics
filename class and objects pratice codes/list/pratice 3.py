#prime position in a given list
def isprime(n):
    if n<2:
        return False
    for i in range(2,n):
        if n%i==0:
            return False
    return True
n=int(input())
c=0
for i in range(2,n+1):
    if isprime(i):
        c+=1
        if i==n:
            print("prime,""position=",c,end="")
        elif i==n:
            print("Not a prime")