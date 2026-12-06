import sys
sys.path.append(r"C:\Users\SOHAM BHATTACHARYYA\OneDrive\Python_progs")
from basicPrograms.moduleconcept.demoSpecial import *
def hello():
    print("Hello")
def bye():
    print("bye")
def main():
    print("Specialname:",__name__)
    hello()
    bye()
    
    
if __name__=="__main__":
    main()
    fun1()