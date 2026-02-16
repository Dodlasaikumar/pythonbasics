# a=int(input())
# b=int(input())
# try:
#     print(a/b)
# except ZeroDivisionError:
#     print("You can't divide by zero!")
# except ValueError:
#     print("Enter a valid number!")
# else:
#     print("code runs sucessfull")
# finally:
#     print("Done")

def set(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
    print(f"Age set to {age}")
try:
    set(22)
except ValueError as e:
    print(e)