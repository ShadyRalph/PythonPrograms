from numpy import *
import random as rn
arr1=array([rn.randint(1,20) for i in range(6)])
print(arr1)
print("Shape:",arr1.shape)
print("Dimensions:",arr1.ndim)
print("Datatype:",arr1.dtype)

arr2=random.randint(1,20,(3,4))
print(arr2)
print("Shape:",arr2.shape)
print("Dimensions:",arr2.ndim)
print("Datatype:",arr2.dtype)

arr3=random.randint(1,20,(2,3,4))
print(arr3)
print("Shape:",arr3.shape)
print("Dimensions:",arr3.ndim)
print("Datatype:",arr3.dtype)

resh=arr1.reshape((2,3))
print("Array1 reshaped:\n ",resh)

resh1=arr2.reshape((2,2,3))
print("Array2 reshaped into 2x2x3 3D shape:\n ",resh1)

resh2=arr2.reshape((6,2))
print("Array2 reshaped in 6x2 2D shape:\n ",resh2)