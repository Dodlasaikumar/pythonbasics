x=int(input("enter number "))
for i in range(x):
    if i%3==0:
        print(1,end="")
    elif i%3==1:
        print("a",end="")
    elif i%3==2:
        print("@",end="")
    if i < x - 1:
        print(",", end="")
    else:
        print(".", end="")
