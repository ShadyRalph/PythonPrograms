from sys import argv
num=n=int(argv[1])
s=0
while(num>0):
    d=num%10
    s+=d
    num=num//10
print("Sum of the digit of",n,":",s)
