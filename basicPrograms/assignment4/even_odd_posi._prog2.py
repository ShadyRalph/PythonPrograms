from random import *
l=[]
for a in range(10):
    l.append(randint(1,100))
#l=[23,2,83,9, 18,20, 55,65,81,79]#sample case
print(l)
even=[]
odd=[]
for i in range(len(l)):
    if i%2==0:
        even.append(l[i])
    else:
        odd.append(l[i])


print(even)
print(odd)
maxev=max(even)
print("Even Maximum:",maxev)
even.remove(maxev)
second_maxev=max(even)
print("Even 2nd Maximum:",second_maxev)

minod=min(odd)
print("Odd Minimum:",minod)
odd.remove(minod)
second_minod=min(odd)
print("Odd 2nd Minimum:",second_minod)


sum=second_maxev+second_minod
print("Sum of 2nd maximum element from list of even positions and 2nd minimum element from list of odd positions: ",sum)