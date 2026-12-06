from numpy import *
arr=arange(1,13).reshape(3,4)
print(arr)

#methode 1;
for i in arr:#goes row-wise
    #print(i) will print each row
    for j in i:
        print(j,end=" ") #prints each element
print()
#method 2:
for i in nditer(arr):#default order of this is C  c style Row major mode
    print(i,end=" ")
print()  
for i in nditer(arr,order='F'):#F means Fortran mode
    print(i,end=" ")
    
print()

#Modifying elemnes in a loop
