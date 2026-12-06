a=int(input("1st number: "))
b=int(input("2nd number: "))
c=int(input("3rd number: "))
avg=float((a+b+c)/3)
print("Average =",avg)
max=0
min=0
if(a>b and a>c):
    max=a
elif(b>a and b>c):
    max=b
else:
    max=c

if(a<b and a<c):
    min=a
elif(b<a and b<c):
    min=b
else:
    min=c

print("Max =",max)
print("Min =",min)
