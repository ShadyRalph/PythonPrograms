import numpy as np
arr1=np.array([['2','17','82'],['54','49','10']],dtype='U4')#U4 means max length of each character in ther array can be be upto 4
print(arr1)

shp=arr1.shape
arr1=arr1.flatten()#or ravel()
#print(arr1)
for i in range(len(arr1)):
    arr1[i]=" ".join(arr1[i]) # string.join(iterable)->places the string charcater in b/w each charcater of the iterable string
print(arr1.reshape(shp))