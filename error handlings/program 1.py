l=[1,7,2,43,53,11]
for i in range(0,len(l)):
    for j in range(i+1,len(l)):
        if l[i]+l[j]==l:
            print(l[i],l[j])
