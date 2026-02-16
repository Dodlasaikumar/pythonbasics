def fun(n,c=0):
  if n==0:
      print(c)
      return 0
  if n%2==0:
      fun(n//2,c+1)
  else:
      fun(n-1,c+1)
fun(100)
