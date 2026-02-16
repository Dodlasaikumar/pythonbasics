x=int(input())
a=x
c=0
while a!=0:
	a=a//2
	c=c+1
y=x
res=0
while y>0:
	rem=y%10
	y=y//10
	res+=rem**c
if res==x:
	print("amstrong")
