# print the alternative numbers between two numbers
a= int(input("Enter start number: "))
b = int(input("Enter end number: "))

for i in range(a+1,b):
    if i  % 2 == 0:
        print(i, end=" ")
