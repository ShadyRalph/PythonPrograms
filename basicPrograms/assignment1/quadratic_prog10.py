from math import sqrt
a=int(input("Enter coefficient a: "))
b=int(input("Enter coefficient b: "))
c=int(input("Enter coefficient c: "))

dis=b**2-4*a*c
if(dis==0):
    print(f"Roots are real and equal. Root: {(-b/(2*a)):.2f}")
elif(dis>0):
    print(f"Roots are real but not equal. Roots: {(-b+sqrt(dis))/(2*a):.2f},{(-b-sqrt(dis))/(2*a):.2f}")
else:
    print(f"Roots are complex. Roots: {-b/(2*a):.2f} + {sqrt(abs(dis))/(2*a):.2f}i, {-b/(2*a):.2f} - {sqrt(abs(dis))/(2*a):.2f}i")