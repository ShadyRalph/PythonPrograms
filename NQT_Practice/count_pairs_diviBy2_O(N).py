import numpy as np
T=int(input())
res=[]
while T!=0:
    count=0
    N=int(input())
    arr=np.array(input().strip().split(' '),dtype=int)
    odd=[i for i in arr if i%2!=0]
    even=[i for i in arr if i%2==0]
    count=int(len(odd)*(len(odd)-1)/2+len(even)*(len(even)-1)/2)
    res.append(count)
    T=T-1
for i in res:
    print(i)
    