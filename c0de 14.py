count1=0
count2=0
count3=0
for i in range(10,101):
    if i%6==0 and i%9==0:
        print(i)
        count1+=1
    if i%6==0:
        count2+=1
    if i%9==0:
        count3+=1
print(" the count of 1 is ",count1)
print(" the count of 2 is ",count2)
print(" the count of 3 is ",count3)