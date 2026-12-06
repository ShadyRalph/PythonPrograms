from numpy import *

zeros1=zeros(10)
print(zeros1)

ones1=ones((2,5),dtype=int)
print(ones1)

myarray2=arange(4,3*5*4+1,step=4,dtype=float).reshape(3,5)
print(myarray2)

arr3=array([[1,2,3],[8,9,0]])
tiled=tile(arr3,3)
print(tiled)

import pandas as pd
series_obj = pd.Series(tiled.flatten())
print(series_obj)