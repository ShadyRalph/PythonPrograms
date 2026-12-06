# NumPy follows these rules to check if two arrays are compatible:

#1. Compare shapes from the right:
# Align shapes from the last dimension.

#2. Dimensions are compatible if:

# i. They are equal, or

# ii. One of them is 1, which allows broadcasting along that axis.

# 3. If shapes are not compatible: NumPy raises a ValueError.


from numpy import *

arr1=array([1,2,3,4])#1x4
arr2=array([1,2,3])#1x3
#print(arr1+arr2)#value error as the shapes are (4,) and (3,) neither shapes match nor there's a 1 when we compare the shapes from right side

arr1=array([1,2,3])#1x3
print("Shape of array1:",arr1.shape)#(3,)
arr2=array([[1],[2],[3]])#3x1
print("Shape of array2:",arr2.shape)#(3,1)
print(arr1+arr2,"\n")#the shapes are different but cmparing shapes from right side, one of them is 1 therefore broadcasting exists

