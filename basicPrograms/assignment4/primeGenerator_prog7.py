def isprime(num):
    if num<2:
        return False
    for i in range(2,num//2+1):
        if num%i==0:
            return False
    return True

def primegenerate(n):
    i=1
    j=1
    while i<=n:
        if(isprime(j)):
            yield j
            j+=1
            i+=1
        else:
            j+=1
            continue
        
sz=int(input("Input the number of prime numbers you want to generate:"))
primeiter=primegenerate(sz)
l=[]
for i in primeiter:
    l.append(i)
print(sz,"Prime numbers:",l)