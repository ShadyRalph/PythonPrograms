from pandas import *
l=[1,2,3,4,5,6]
var=DataFrame(l)
print(var)
print(type(var))

d={'a':[1,2,3,4,5,6],'b':list(range(20,26)),'c':[5,6,7,8,9,23],1:[4,5,6,7,8,9]}
var=DataFrame(d)
print(var)
print(type(var))



var=DataFrame(d,columns=["a",1])
print(var)
print(type(var))

var=DataFrame(d,columns=["a",1],index=["a","b","c","d","e","f"])
print(var)
print(type(var))

l=[[1,2,3,4,5],[2,3,4,5,6]]
print(l)
var=DataFrame(l)
print(var)
print(type(var))

sr={'s':Series([1,2,3,4]),"r":Series([3,4,5,6])}
var=DataFrame(sr)
print(var)
print(type(var))