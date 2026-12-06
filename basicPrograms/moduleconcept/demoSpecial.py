import sys
sys.path.append(r"C:\Users\SOHAM BHATTACHARYYA\OneDrive\Python_progs")

import basicPrograms.moduleconcept.specialname as sn
def fun1():
    print("From Fun1")
def fun2():
    print("From Fun2")
def main():
    print("demo: ",__name__)
    fun1()
    fun2()
    
if __name__ == "__main__" :
    main()
    sn.main()