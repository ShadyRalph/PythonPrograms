import numpy as np
arr1=np.array([[1,2],[3,4]])

#tile(A, reps) → repeats an array A along specified axes.
# where reps → number of repetitions along each axis 
#               If int → repeats along flattened array
#               If tuple → specifies repetitions along each axis
arr2=np.tile(arr1,4)
print("4 times along the flattened axis\n",arr2,"\n")

arr2=np.tile(arr1,(4,1))
print("4 times along axis 0 and 1 time along axis 1\n",arr2,"\n")

arr2=np.tile(arr1,(4,1,1))
print("4 times along axis 0, 1 time along axis 1 and 1 time along axis 2\n",arr2,"\n")

arr2=np.tile(arr1,(4,1,1,1))
print("4 times along axis 0, 1 time along axis 1, 1 time along axis 2, 1 time along axis 3\n",arr2,"\n")

arr2=np.tile(arr1,(4,3))
print("4 times along axis 0, 3 times along axis 1\n",arr2,"\n")



arr2=np.tile(arr1,(10,5,1,1))
print("10 times along axis 0, 5 times along axis 1, 1 time along axis 2, 1 time along axis 3\n",arr2,"\n")

print("Shape:", arr2.shape)
print("first block along axis 0\n",arr2[0, :, :, :])
print("second block along axis 0\n",arr2[1, :, :, :])
print("tenth block along axis 0\n",arr2[9, :, :, :])

print("fifth block along axis 1\n",arr2[:, 4, :, :])

print("first block along axis 2\n",arr2[:, :, 0, :])

print("first block along axis 3\n",arr2[:, :, :, 0])


arr2=np.tile(0,(4,3))
print("0's 4 times along axis 0, 3 times along axis 1\n",arr2,"\n")