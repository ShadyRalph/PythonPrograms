import numpy as np
print("Input:")
T=int(input(""))
res=list()
if T>=1 and T<=100:
    while T!=0:
        count=0
        k=0
        N=int(input(""))
        if N>=2 and N<=10**5:
            arr=np.array(input("").strip().split(' '),dtype=int)
        for i in arr:
            if i<0 or i>10**5:
                k=1
                break
        if k==1:
            break
        else:
            for i in range(len(arr)):
                for j in range(len(arr)):
                    if i!=j:
                        if (arr[i]+arr[j])%2==0:
                            count=count+1
            res.append(int(count/2))
        T=T-1
print("Output:")
for i in res:
    print(i)
    