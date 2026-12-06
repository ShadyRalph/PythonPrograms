def add(a,b):
    print(f"{a}+{b} =",end=" ")
    return a+b

def alter(func):
    def conditionRes(a,b):
        if a<0:
            a=0
        if b<0:
            b=0
        return func(a,b)
    return conditionRes

add1=alter(add)
num1,num2=map(int,input("Enter two numbers with a comma:").strip().split(","))
print("Sum without decorator: ")
print(add(num1,num2))
print("Sum with decorator: ")
print(add1(num1,num2))


