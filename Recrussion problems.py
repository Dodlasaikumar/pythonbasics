# def fun(n):
#     if n==0:
#         return 0
#     elif n%2==0:
#         return fun(n/2)+1
#     else:
#         return fun(n-1)+1
# print(fun(7))
#find fibonacci number nth number using recursion
# def fun(n,a,b):
#     if n>=1:
#         c=a+b
#         a=b
#         b=c
#         return fun(n-1,a,b)
#     else:
#         return a
# n=int(input())
# print(fun(n-1,a=0,b=1))

# l=[1,0,1,0,3,0,4,5,0]
# c=0
# def fun(l,c):
#      if 0 in l:
#          c=c+1
#          l.remove(0)
#          return fun(l,c)
#      else:
#          return c
# print(fun(l,c))
#
# l=[1,2,0,2,0,8,0]
# i=0
# def fun(l,i):
#     if i==len(l):
#         return 0
#     if l[i]==0:
#         return fun(l,i+1)+1
#     else:
#         return fun(l,i+1)
# print(fun(l,i))