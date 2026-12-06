from numpy import *
print("without datatype")
arr3=array([7.0,0,-1,4,-8])
print(arr3)
# print(dir(arr3))
# print(help(arr3))
print(type(arr3))
print(arr3.ndim)
print(arr3.shape)
print(arr3.dtype)
print(arr3.astype(bool))
print()

print("using a-range function arange(first element,Upper Bound,gap difference)/ arange(upperbound)")
arr4=arange(10)
print(arr4)

arr4=arange(1,5,2)
print(arr4)


arr4=arange(1,5,.5)
print(arr4)

arr4=arange(1,5,.1)
print(arr4)
print()

print("using linspace(first element,last element,no of elements)")
arr3=linspace(0,7,8)
print(arr3)
arr3=linspace(0,6,10)
print(arr3)
arr3=linspace(0,10)#by default into 50 parts
print(arr3)
print()

print("using logspace(start ,stop element,no. of elements); resultant array elements[i]=base^(start+i*stop-start/(no. of elements))")
arr5=logspace(0,10,5,dtype=int)
print(arr5)
print()


print("zeros(no. of elements/dimensions,dtype) & ones(no. of element/dimensions,dtype): ")
arr6=zeros(5,dtype=int)
print(arr6)
arr6=zeros((3,2),dtype=int)
print(arr6)
arr7=ones(8)
print(arr7)
arr7=ones((2,3,2),dtype=float)
print(arr7)
print()


print("operations with array")
arr8=array((1,2,5,7,2))
print(arr8)
arr8=arr8+3
print(arr8)
arr9=array([8,6,7,1,2])
print(arr8-arr9)
print("arr8:",arr8)
print("Sum of elements of arr8:",sum(arr8))
print("Sin of each element in arr8:",sin(arr8))
print("Cos of each element in arr8:",cos(arr8))
print("Cosh of each element in arr8:",cosh(arr8))
print("Max and Min in arr8:",max(arr8),",",min(arr8))
