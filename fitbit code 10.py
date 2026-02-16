x = int(input("enter number "))
flag=0
for i in range(1, x + 1):
    if i % 10 == 1:
        print(1)
    elif i % 5 == 0:
        print("fitbit ")
        if flag==0: # flag=1-flag # flag=~flag
           flag=1
        else:
            flag=0
    elif i % 2 == flag:
           print("fit")
    else:
        print("bit")
