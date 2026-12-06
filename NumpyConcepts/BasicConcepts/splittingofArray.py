from numpy import *
##Joining Arrays:
arr1=random.randint(1,20,(3,4))
arr2=random.randint(1,20,(3,4))
print("Array1:\n",arr1)
print("Array2:\n",arr2)
print((arr1,arr2))

#concatenate((array1,array2),axis=): concatenates a tuples of two arrays
print("After concatenation(by default col-wise):\n",concatenate((arr1, arr2)))
print("After concatenation row-wise:\n",concatenate((arr1, arr2),1))
print("After concatenation col-wise:\n",concatenate((arr1, arr2),0))

#joining using stack
print("After stacking (by default col-wise):\n",stack((arr1, arr2)))
print("After stacking row-wise:\n",stack((arr1, arr2),axis=1))
print("After stacking col-wise:\n",stack((arr1, arr2),axis=0))

print("After hstacking (by default row-wise):\n",hstack((arr1, arr2)))
print("After vstacking (by default col-wise):\n",vstack((arr1, arr2)))
print("After dstacking :\n",dstack((arr1, arr2)),"shape=",dstack((arr1, arr2)).shape)


#array_split(ary, indices_or_sections, axis=0): 
# where indices_or_sections = Number of splits (int) or list of indices where to split
arr2=array([1,2,3,4,5,6])
print("Array1:\n",arr2)
print("Array_splitting(by default each col ele in a row):\n",array_split(arr2,3),"\n")
print("Array_splitting each col ele in a row:\n",array_split(arr2,3,axis=0),"\n")
print("Array_splitting(by default each col ele in a row):\n",array_split(arr2,6),"\n")
arr1=random.randint(1,20,(3,4))
print("Array1:\n",arr1)
print("Array_splitting(by default each col ele in a row):\n",array_split(arr1,3))
print("Array_splitting(by default each col ele in a row):\n",array_split(arr1,2))
print("Array_splitting(by default each col ele in a row):\n",array_split(arr1,4))
print("Array_splitting(by default each col ele in a row):\n",array_split(arr1,12,0))

print("Array_splitting each row element down a column:\n",array_split(arr1,4,axis=1))
print("Array_splitting each col ele in a row:\n",array_split(arr1,4,axis=0))
print(type(array_split(arr1,3)))



#split()


