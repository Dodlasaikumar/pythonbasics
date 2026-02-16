# r=5
# c=4
# for i in range(1,r+1):
#     for j in range(1,c+1):
#         if i==1 or i==r or j==1 and j==c:
#             print("*",end="")
#         else:
#             print(" ",end="")
#     print("")
r=5
c=4
for i in range(1,r+1):
    for j in range(1,c+1):
        if i==1 or i==r or j==1 or j==c:
            print(" ",end="")
            print("*" * c-2,end="")
            print("")
        else:
            print('*',end="")
            print(" " * c-2,end="")
            print('*')