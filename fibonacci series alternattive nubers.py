a=0
b=1
count=0
x=int(input("enter the number="))
y=int(input("enter the number="))
for i in range(x,y+1):
    if i%2==0:
        print(a,end=" ")
    c=a+b
    a=b
    b=c
count+=1