#Tuples () are immutable i.e values can't be changed
tup=(21,36,14,25)
print(tup)
print(tup[3])
print(tup[1:])
tup=(36,21,36,14,25)
#tup[3]=90 #cant be changed
#print(tup[3])
#tuples functions
print(tup.count(36))
print(tup.index(14))

print(dir(tuple()))

#Set {}  collection of unique elements
print("SETS:")
s={22,25,77,45,89}
print(s)

s={22,25,77,45,89,22,89}
print(s)##repeatation is not shown since set only shows unique elements

#print(s[1]) ##there is no indexing in set as sequencing is random

##set functions
print()
s.add(78)
print(s)

s.update([99,178,33],(53,11,1,4),{9,7,21,15})
print(s)
print(list(s))


s.remove(99)
print(s)

s.discard(4)
print(s)

s.discard(4)#if not found does nothing
print(s)

#s.remove(4)#if not found throws error
#print(s)

r=s.pop()#removes and returns a random element
print(s,"\nPopped element:",r)

s.clear()#removes all the element from the set
print(s)#shows set() meaning empty set

#s.pop()#if set is empty then shows KeyError: 'pop from an empty set'
print(dir(set()))
print(dir(dict))