# l=[1,30,63,77,89,66]
# max=l[0]
# for i in range(0,len(l)):
#     if l[i]>max:
#         max=l[i]
# print(max)

######################################################################
# l=list(map(int,input().split()))
# max=l[0]
# for i in range(0,len(l)):
#     if l[i]>max:
#         max=l[i]
# max2=l[0]
# for i in range(0,len(l)):
#     if l[i]>max2 and l[i]<max :
#         max2=l[i]
# max3=l[0]
# for i in range(0,len(l)):
#     if l[i]>max3 and l[i]<max2:
#         max3=l[i]
# print(max)
# print(max2)
# print(max3)
###############################################################################################
l=list(map(int,input().split()))
max1=max2=l[0]
for i in range(0,len(l)):
    if l[i]>max1:
        max2=max1
        max1=l[i]
    elif l[i]>max2 and l[i]<max1:
        max2=l[i]
print(max1)
print(max2)