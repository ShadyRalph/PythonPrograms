from random import *
l= list(randint(0,20) for i in range(20))
print(l)

diviby3_5=set(filter(lambda num: num%3==0 and num%5==0,l))
print("Divisible bt 3 and 5:",diviby3_5)

sq=list(map(lambda x: x*x,l))
print("Square of the list:",sq)

l=[]
for i in range(5):
    l.append(int(input("Enter a number:")))
print(l)

from functools import reduce
prod=reduce(lambda acc,cur:acc*cur,l)
print("Product of all numbers:",prod)