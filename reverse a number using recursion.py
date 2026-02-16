def reverse_number(n, rev=0):
    if n == 0:
        return rev
    else:
        c=n%10
        rev = (rev * 10) + c
        return reverse_number(n // 10, rev)
num=23455
print(reverse_number(num))
