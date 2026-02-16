# l=list(map(int,input().split()))
# n=len(l)
# for i in range(0,n):
#     for j in range(i,n):
#         for k in range(i,j+1):
#             print(l[k],end=" ")
#         print()

n = int(input())

# if n <= 0:
#     print("Invalid Input")
# else:
#     printed = 0
#     num = 2
#
#     while printed < n:
#         for i in range(2, num):
#             if num % i == 0:
#                 break
#         else:
#             if printed == n - 1:
#                 print(num)
#             else:
#                 print(num, end=", ")
#             printed += 1
#
#         num += 1
n = int(input())

if n <= 0:
    print("Invalid Input")
else:
    count = 0
    num = 2
    result = []

    while count < n:
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            result.append(str(num))
            count += 1

        num += 1

    print(", ".join(result))