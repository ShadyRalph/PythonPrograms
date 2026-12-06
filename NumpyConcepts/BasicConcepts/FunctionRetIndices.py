import numpy as np
# argsort(array): Returns indices of each specific axis that would sort an array .
# Works along a specific axis.
# Create a 2D array (3x4)
arr = np.array([[50, 20, 30, 40],
                [15, 60, 25, 10],
                [35, 45, 55, 5]])

print("Original array:\n", arr, "\n")

print("Argsort by default row-wise:\n",np.argsort(arr),"\n")
# Row-wise argsort (axis=1)
row_indices = np.argsort(arr,1)
print("Row-wise argsort (indices that would sort each row):\n", row_indices, "\n")

# Column-wise argsort (axis=0)
col_indices = np.argsort(arr, axis=0)
print("Column-wise argsort (indices that would sort each column):\n", col_indices, "\n")

#where(condition with array, array): Returns a tuple of arrays: (row_indices, column_indices) where the condition is True.
arr=np.random.randint(0,20,(4,3))
print("Original array:\n",arr)
print("Indices where array elements are > 10:",np.where(arr>10))
#where(condition with array, array, x):Returns a tuple of arrays: (row_indices, column_indices) where the condition is True and x when False
print(np.where(arr != 0, arr, -1))  # Output: [-1  2 -1  3]

#nonzero(array)->returns indices of the array where the element is 0
arr2 = np.array([[0, 1, 0], [2, 0, 3]])
print("arr2:\n",arr2,"\n")
print(np.nonzero(arr2))  
# Output: (array([0, 1, 1]), array([1, 0, 2]))  
# Means positions: (0,1), (1,0), (1,2)

#argmax(array,axis)
arr2 = np.array([[3, 1, 4], [2, 5, 0]])
print(np.argmax(arr2, axis=0))  # Output: [0 1 0]
print(np.argmax(arr2, axis=1))  # Output: [2 1]

#argmin(array,axis)
arr2 = np.array([[3, 1, 4], [2, 5, 0]])
print(np.argmin(arr2, axis=0))  # Output: [1 0 1]
print(np.argmin(arr2, axis=1))  # Output: [1 2]