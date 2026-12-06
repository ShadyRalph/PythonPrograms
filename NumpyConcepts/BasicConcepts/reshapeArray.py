from numpy import *
arr=arange(1,13,1)
print(arr,"\n")

#reshape(dimensions in brackets)
reshaped=arr.reshape(3,4)
print(reshaped,"\n")

# reshaped=arr.reshape(3,3)#ValueError: cannot reshape array of size 12 into shape (3,3)
# print(reshaped,"\n")

# reshaped=arr.reshape(3,5)#ValueError: cannot reshape array of size 12 into shape (3,5)
# print(reshaped,"\n")


#flatten() and ravel() converts multi dimensional array into 1D array
flattened=reshaped.flatten()
print(flattened,"\n")

flattened[0]=99
print(flattened)
print(reshaped,"\n")#flatten does not affect the original array rather it creates a separate mem. space for flattened
#flattened[12]=99 won't be possible
raveled=reshaped.ravel()
print(raveled,"\n")

raveled[2]=44
print(raveled)
print(reshaped,"\n")#ravel affects the original array that means ravel only changes the view of the original array and shares the same memory
#raveled[12]=44 won't be possible