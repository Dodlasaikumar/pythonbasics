def pal(x):
    temp=x
    rev=0
    rem=0
    while temp>0:
        rem=temp%10
        rev=rev*10+rem
        temp=temp//10
    if temp==rev:
        return True
    return False
a=int(input())
b=int(input())
c=0
for i in range(a+1,b):
    if pal(i):
        print(i)
        c=c+1