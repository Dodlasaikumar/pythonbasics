c=1
char=0
for ch in range(ord('97'),ord('z')+1):
     if c%2==1:
        print(chr(ch),end=" ")
        c=c+1