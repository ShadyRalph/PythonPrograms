import numpy as np

# 1D array example
weight = np.array([50.7, 52.5, 50, 58, 55.63, 73.25, 49.5, 45])
print(np.min(weight))      # Minimum value -> 45.0
print(np.max(weight))      # Maximum value -> 73.25
print(np.amin(weight))     # Minimum value -> 45.0 (same as np.min)
print(np.amax(weight))     # Maximum value -> 73.25 (same as np.max)
print(np.ptp(weight))      # Range = max - min -> 28.25
print(np.percentile(weight, 60)) # 60th percentile -> 53.126
print(np.mean(weight))     # Mean weight -> 54.3225
print(np.average(weight))  # Average weight -> 54.3225
print(np.percentile(weight, 70))#55.317
print(np.median(weight))   # Median weight -> 51.6
print(np.var(weight))      # Variance -> 64.84710625
print(np.std(weight), "\n\n")  # Standard deviation -> 8.05276125


# 2D array example
weight = np.array([[50.7, 52.5, 50], 
                   [58, 55.63, 66.7],
                   [73.25, 49.5, 45]])
print("Array:\n", weight, "\n")

print(np.max(weight))
print(np.min(weight))
print(np.mean(weight))
print(np.median(weight))
print(np.var(weight))
print(np.std(weight))
print(np.percentile(weight, 70))
print("Minimum axis wise:")
print(np.min(weight,1))    # Minimum value row-wise -> [50.   55.63 45.  ]
print(np.min(weight,0))    # Minimum value column-wise -> [50.7 49.5 45. ]
print("Maximum axis wise:")
print(np.max(weight,1))    # Maximum value row-wise -> [52.5 66.7 73.25]
print(np.max(weight,0))    # Maximum value column-wise -> [73.25 55.63 66.7]
print("Mean axis wise:")
print(np.mean(weight,1))   # Row-wise mean -> [51.06666667 60.77666667 55.25]
print(np.mean(weight,0))   # Column-wise mean -> [60.65 52.54333333 53.23333333]
print("Median axis wise:")
print(np.median(weight,1)) # Row-wise median -> [50.7 58.0 49.5]
print(np.median(weight,0)) # Column-wise median -> [58.0 52.5 50.0]
print("variance axis wise:")
print(np.var(weight,1))    # Row-wise variance -> [2.15555556 34.57515556 107.25]
print(np.var(weight,0))    # Column-wise variance -> [74.50888889 6.12611111 72.59222222]
print("standard deviation axis wise:")
print(np.std(weight,1))    # Row-wise standard deviation -> [1.46821338 5.87937048 10.35763547]
print(np.std(weight,0))    # Column-wise standard deviation -> [8.63197088 2.47509428 8.52364648]
