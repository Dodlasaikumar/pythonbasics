def isprime(x):
    for i in range(2,x):
        if x<2:
            return False
        if x%i==0:
           return False
    else:
        return True

c=0
for i in range(1,101):
    if isprime(i):
      c+=1
      if c%2==1:
           print(i,end=", ")
