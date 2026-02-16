l=list(map(int,input().split()))
k=2
for i in range(0,len(l)-k+1):
    for j in range(i,i+k):
        if l[j]>0:
            print(l[i],end="")
            break

# print(8)
# print(13, end=" ")
# print(21)
#
#
# list=[1,2,3,4,90,6,0]
# list.insert(1,78)
# print(list)