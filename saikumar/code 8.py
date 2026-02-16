a=int(input("enter number"))
b=int(input("enter number"))
c=0
for i in range(a+1,b):
    if i%2==0:
       if c%2==0:
           print(i,end=" ")
       c=c+1 