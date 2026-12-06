from numpy import *
arr1=random.randint(1,20,(3,3))
arr2=random.randint(1,20,(3,3))
print("Array1:\n",arr1)
print("Array2:\n",arr2)

print("Addition: ",add(arr1,arr2),"\n")
print("Subtraction: ",subtract(arr1,arr2),"\n")
print("Multiplication: ",multiply(arr1,arr2),"\n")
print("Division: ",round(divide(arr1,arr2),2),"\n")
print("Transpose of array1:\n",arr1.T)
print("Transpose of array2:\n",arr2.transpose())