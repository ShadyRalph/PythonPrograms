from math import ceil
from math import log2
def chk_range(x):
    if(x<1 or x>255):
        return False
    else:
        return True
    
def find_n(x):
    """n=0
    while(2**n<=x):
        n+=1"""
    n=ceil(log2(x))
    return n

while(True):
    try:
        x=int(input("Number of registers in the CPU: "))
        if (chk_range(x) == False):
            print("Invalid!! Enter any integer from 1 to 255")
        else:
            n=find_n(x)
            print("The number of bits for the Register field in the Instruction format is:",n)
            break
    except Exception as e:
        print("Error!! Enter an integer")
    
        
        

