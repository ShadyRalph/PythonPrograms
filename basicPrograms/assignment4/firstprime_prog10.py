def isprime(num):
    if num<2:
        return False
    for i in range(2,int(num**0.5)+1):
        if num%i==0:
            return False
    return True

l = list(map(int, input("Enter the numbers in the list separated by space: ").strip().split()))
print(l)
for i in l:
    if isprime(i):
        print("First prime no. in the list:",i)
        break
