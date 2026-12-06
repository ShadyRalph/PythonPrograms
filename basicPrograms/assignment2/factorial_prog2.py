def facto(b):
    if(b==0 or b==1):
        return 1
    return b*facto(b-1)

n=int(input("Enter a number: "))
prod=1
n1=n
while(n>0):
    prod*=n
    n=n-1
print("Factorial of",n1,"is",prod)
n2=int(input("Enter a number: "))
print("Factorial of",n2,"is",facto(n2))    