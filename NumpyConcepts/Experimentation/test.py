import numpy as np
arr=np.array([1,2,3,5,7,23,10])
print(arr)
bool_arr=arr>4
new_arr=arr[bool_arr]
print(new_arr)