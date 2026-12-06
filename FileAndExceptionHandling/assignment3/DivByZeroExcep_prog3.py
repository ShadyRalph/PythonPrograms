try:
    nums=input("Enter number1 & number2 with a comma:")
    num1,num2=map(int,nums.strip().split(","))
    try:
        if(num2==0):
            raise ArithmeticError("Divided by 0")
        res=num1/num2
        print("Result: ",res)
    except ArithmeticError as a:
        print("Error: ",a)
except Exception:
    print("Not separated by comma")
