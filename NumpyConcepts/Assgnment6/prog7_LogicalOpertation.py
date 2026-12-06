import numpy as np
arr1=np.array([[3,4,5],[7,8,9],[2,5,1]])
arr2=np.array([[3,4,5],[7,11,20],[3,5,1]])

print(np.equal(arr1,arr2),"\n")
print(np.not_equal(arr1,arr2),"\n")
print(np.greater_equal(arr1,arr2),"\n")
print(np.greater(arr1,arr2),"\n")
print(np.less(arr1,arr2),"\n")
print(np.less_equal(arr1,arr2),"\n")