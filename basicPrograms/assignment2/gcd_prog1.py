def gcd_recursive(a,b):
    if (b == 0):
        return a
    return gcd_recursive(b, a % b)

def gcd(a,b):
    while(b!=0):
        t=b
        b=a%b
        a=t
    return a
l=[]
a=int(input("Enter 1st number: "))
b=int(input("Enter 2nd number: "))
g1=gcd(a,b)
print(g1,"is the gcd of",a," and ",b)

n=int(input("Enter n: "))
for i in range(0,n):
   num=int(input(f"Enter the {i}th number: "))
   l.append(num)
res=l[0]
for i in range(1,n):
    res=gcd_recursive(res,l[i])
print("The gcd of the numbers ",l,"is ",res)
    
 