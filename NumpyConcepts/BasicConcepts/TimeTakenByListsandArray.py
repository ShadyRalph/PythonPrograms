from time import *
# start=time()
# a=[i for i in range(100000000)]
# b=[i for i in range(100000000,200000000)]
# print(time()-start)#10.846676349639893 sec
# c=[]
# for i in range(len(a)):
#     c.append(a[i]+b[i])
# print(time()-start)#28.652942419052124 sec

from numpy import *
start=time()
a=arange(100000000)
b=arange(100000000,200000000)
print(time()-start)#0.24066877365112305 secs
c=a+b
print(time()-start)#0.42906904220581055 secs