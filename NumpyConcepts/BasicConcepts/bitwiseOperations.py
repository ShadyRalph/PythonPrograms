a = 5  # binary: 0101
b = 3  # binary: 0011

print(a & b)  # 0101 & 0011 = 0001 -> 1
print(a | b)  # 0101 | 0011 = 0111 -> 7
print(a ^ b)  # 0101 ^ 0011 = 0110 -> 6
print(~a)     # ~0101 = -(0101 + 1) = -6
print(a << 1) # 0101 << 1 = 1010 -> 10
print(a >> 1) # 0101 >> 1 = 0010 -> 2

import numpy as np

arr1 = np.array([5, 2, 7])
arr2 = np.array([3, 4, 1])

#and,or,xor
print(np.bitwise_and(arr1,arr2),"same as",arr1 & arr2)
print(np.bitwise_or(arr1,arr2),"same as",arr1 | arr2)
print(np.bitwise_xor(arr1,arr2),"same as",arr1 ^ arr2)

#invert(array)
print(np.invert(arr1),"same as",~arr1)

#left_shift(array,number of bits to be shifted) & right_shift(array,num)
print(np.left_shift(arr1,1),"same as",arr1 << 1)
print(np.right_shift(arr1,1),"same as",arr1 >> 1)

print(np.left_shift(arr1,arr2),"same as",arr1 << arr1)
print(np.right_shift(arr1,arr2),"same as",arr1 >> arr2)