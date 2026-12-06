def multiply(a,b):
    res=0
    for i in range(1,a+1):
        res=res+b
    return res
def fact(n):
    if n==1 or n==0:
        return 1
    return multiply(n,fact(n-1))
res=[]
T=int(input())
while T!=0:
    N=int(input())
    res.append(fact(N))
    T=T-1
for i in res:
    print(i)