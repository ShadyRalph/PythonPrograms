from pandas import *
l=[2,3,4,5,6,7]
var=Series(l)
print(var)
print(type(var))

print(var[2])#4


var=Series(l,index=['a','s','d','f','r','w'],dtype=float)
print(var,"\n")
print(type(var),"\n")
print(var[2],"\n")

dic={"names":["py","c","c++","java"],"rank":[1,4,3,2],"por":[4,5,6,7]}
var1=Series(dic)
print(var1,"\n")

s=Series(12,)
print(s)
print(type(s))

s=Series(12,index=[1,2,3,4])
print(s)
print(type(s))

s1=Series(12,index=[1,2,3,4,5,6,7,8])
s2=Series(12,index=[1,2,3,4])
print(s1+s2)#no broadcast error

