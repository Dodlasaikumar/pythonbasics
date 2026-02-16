x=int(input("enter number "))
mets=0
while x!=0:
    if x%2==0:
        x=x//2
    else:
        x=x-1
    mets=mets+1
print(mets)