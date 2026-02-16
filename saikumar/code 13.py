a=10
b=100
count6=0
count9=0
both=0
for i in range(a,b+1):
    if i%6==0 :
        print(i,end=",")
        count6+=1
print(count6)
for i in range(a,b+1):
    if i%9==0 :
        print(i,end=",")
        print(i)
        count9+=1
print(count9)
for i in range(a,b+1):
    if  i%6==0 and i%9==0 :
        print(i,end=",")
        both+=1
print(both)
