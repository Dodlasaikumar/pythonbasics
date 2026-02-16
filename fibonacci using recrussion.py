#nth fibonacci  using recrussion
def fibonacci(n,a=0,b=1):
    if n==1:
        return a
    return fibonacci(n-1,b,a+b)
print(fibonacci(89))