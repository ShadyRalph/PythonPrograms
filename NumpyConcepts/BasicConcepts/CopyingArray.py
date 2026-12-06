from numpy import *
##copying an array
arr=array([1,2,3,4,5,6,7,8],int)
print(arr)
arr2=array(arr)#deep copy since copy is bydefault True
print(arr2)
arr2[3]=9
print(arr)
print(arr2)
print(id(arr))
print(id(arr2))
print(arr.base is arr2.base)

print()
arr2=array(arr,copy=False)#arr2 and arr will have the same mem location #shallow copy
print(arr2)
arr2[3]=10
print(arr)
print(arr2)
print(id(arr))
print(id(arr2))
print(arr.base is arr2.base)

print()
ar2=arr#shallow copy
print(arr)
print(ar2)
print(id(arr))
print(id(ar2))
print(arr.base is ar2.base)

print()
ar3=arr.view()#shallow copy
print(arr)
print(ar3)
print(id(arr))
print(id(ar3))
ar3[2]=5
print(arr)
print(ar3)
print(arr.base)
print(ar3.base)
print(ar3.base is arr)#if true then shares the same data buffer therefore changes in anyone array affects the other array

print()
ar3=arr.copy()#deepcopy
print(arr)
print(ar3)
print(id(arr))
print(id(ar3))
ar3[2]=18
print(arr)
print(ar3)
print(arr.base)
print(ar3.base)
print(ar3.base is arr)