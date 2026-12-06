from random import *

l=[ x for x in range(1,21)]
print(l)
print()

odd=[ x for x in range(1,21)if x%2!=0]
even=[ x for x in range(1,21)if x%2==0]
print(odd)
print(even)
print()

l=[ randint(1,100) for x in range(20)]
print(l)
print()


NoMultipleOf1st=[x for x in l if x%l[0]!=0]
print(NoMultipleOf1st)

d = {x: x**2 for x in range(5)}
print(d)  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

s = {x**2 for x in range(5)}
print(s)  # {0, 1, 4, 9, 16}

t = tuple(x**2 for x in range(5))
print(t)  # (0, 1, 4, 9, 16)
