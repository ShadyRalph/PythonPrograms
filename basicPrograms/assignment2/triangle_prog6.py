
from math import sqrt
def TriCheck(a=10,b=10,c=10):
    if(a+b>c and b+c>a and a+c>b):
        return True
    else:  
        return False
    
def TriType(a=10,b=10,c=10):
    if(a==b==c):
        print("Equilateral Triangle")
    elif(a==b or b==c or c==a):
        print("Isosceles Triangle")
    else:
            print("Scalene Triangle")
            
def TriArea(a=10,b=10,c=10):
    if(TriCheck(a,b,c)==False):
        print("Not a valid Triangle")
    else:
        TriType(a,b,c)
        s=(a+b+c)/2
        ar=sqrt(s*(s-a)*(s-b)*(s-c))
        print(f"Area of the triangle is {ar:.2f}")
        
TriArea()
a=int(input("Enter a number: "))
b=int(input("Enter a number: "))
c=int(input("Enter a number: "))
TriArea(a,b,c)


