def fibo(a,b,n):
    if(n==0):
        return
    c=a+b
    print(c,end=" ")
    return fibo(b,c,n-1)

n=int(input("Enter a number: "))
a=-1
b=1
for i in range(0,n):
    c=a+b
    print(c,end=" ")
    a=b
    b=c
n1=int(input("\nEnter a number: "))
fibo(-1,1,n1)

    
        
    
    