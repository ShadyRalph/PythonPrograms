from numpy import *

arr=array([[2,5,7],[8,8,1]])#2x3 matrix
print(arr)
arr=array([[2,5,7],[8,8,1],[9,9,6]])#3x3 matrix
print(arr)
##arr=array([[2,5,7],[8,8,1],[9,9,6,8]])#will give error since last row has 4 columns

#reshaping array
print()
arr2=array([2,6,7,1,4,5])
arr2=arr2.reshape(3,2)
print(arr2)
arr2=arr2.reshape(2,3)
print(arr2)

arr2=array([[2,6,7,1,4,5],[7,8,10,3,4,8]])#2x6
print(arr2)
arr2=arr2.reshape(4,3)
print(arr2)
print()
arr2=arr2.reshape(2,2,3)
print(arr2)

