def factorial(num):
  fact=1
  for i in range(1,num+1):
    fact=fact*i
  return fact
n=int(input().strip())
l=[]
total=0
for i in range(0,n+1):
  f=factorial(i)
  l.append(str(f))
  total=total+f
print("+".join(l)+"="+str(total))
