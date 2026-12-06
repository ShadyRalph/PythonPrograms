
##array is used to store same type of data, is mutable in python and its size can be changed
#import array as arr
#arr.array()
#or
from array import *
vals=array('i',[5,9,-8,4,3])#-8 allowed as its i i.e signed integer
print(vals)

#vals=array('I',[5,9,-8,4,3])# I is unsigned so -8 is not allowed
#print(vals)

print(vals.buffer_info())#gives the location and size of the array#(2522162897104, 5)
print(vals.typecode)#gives the type of array #i
vals.reverse()#reverses the original array
print(vals)

vals.append(99)
print(vals)
vals.extend([4,5,5,6,8,99])
print(vals)

print("No. of 5 in the array:",vals.count(5))

print("First index of 99:",vals.index(99))

print(vals[0],vals[2],vals[len(vals)-1],vals[-1],"\n",vals[2:])

for i in range(len(vals)):
    print(vals[i],end=" ")
print()

for ele in vals[:-1]:
    print(ele,end=",")
print(vals[-1])
    
new_arr=array(vals.typecode,[a for a in vals])#Copying an array

for ele in new_arr[:-1]:
    print(ele,end=",")
print(new_arr[-1])

print("With while Loop: ")
k=0#need the variable to be initialised before using it in while loop
while k<len(new_arr):
    print(new_arr[k],end=" ")
    k+=1
print()

new_arr=array(vals.typecode,[a**2 for a in vals])#squaring the vals array ans storing in new array

for ele in new_arr[:-1]:
    print(ele,end=",")
print(new_arr[-1])


del vals[0:]#to clear all the elements in the array but 'del vals' will give error
print(vals)#array('i')
#Input in array
arr2=array('i',[])
len=int(input("Enter the length of the array:"))
for i in range(len):
    ele=int(input("Enter the value:"))
    arr2.append(ele)
print(arr2)

#Searching in array
srch=int(input("Enter the search element:"))
k=0
for e in arr2:
    if(e==srch):
        print(k)
        break
    k+=1
print(arr2.index(srch))


