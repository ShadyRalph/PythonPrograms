from numpy import *
arr=linspace(1,12,12,dtype=int).reshape(4,3)
print(arr,"\n")

print("Row 0:",arr[0],"\n")
print("Row 1:",arr[1],"\n")
print("Row 3 (or -1):",arr[-1],"\n")

print(arr[0][1],"\n")
print(arr[0][-1],"\n")

print(arr[-1][-1],"same as",arr[3][2],"\n")
print(arr[2,2],"same as",arr[2][2],"\n")#direct 2D indexing and chained indexing

#modifying elments and rows
print(arr,"\n")
arr[-1]=12#making all the elements of last row as 9
print(arr,"\n")
arr[1,2]=9
print(arr,"\n")

print(arr[0]+4,"\n")
arr[1]+=2
print(arr,"\n")

#slicing
arr=linspace(1,24,24,dtype=int).reshape(4,6)
print("Slicing:","\n")
print("Original array:\n",arr,"\n")
print(arr[:],"\n")
print(arr[0:4],"\n")
print(arr[0:2],"\n")
print(arr[0:1,1:],"\n")#[[2 3 4 5 6]] row 1 from 2nd col to the last col
print(arr[0:2,1:4],"\n")#[[ 2  3  4]
                        #[ 8  9 10]] 1st and 2nd row from col 1 to 3
print(arr[1:5,1:],"\n")#Slices rows AND columns at the same time
print(arr[1:5][1:],"\n")#Slice rows first → then slice rows again on the result (columns untouched)

print("col 0:",arr[0:,0],"\n")
print("col 1:",arr[0:,1],"\n")
print("col 2 and 3:\n",arr[0:,2:4],"\n")

print("Original array:\n",arr,"\n")
print(arr[0:3:2],"\n")
print(arr[0:3:2,1:5:2],"\n")
print("Cols 1 and 3:\n",arr[0:,1:4:2],"\n")

