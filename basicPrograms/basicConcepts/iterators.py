l=[1,2,3,4,5,6,7,8]
iterl=iter(l)#iterator object of l created
print(iterl.__next__())
print(next(iterl))
print(iterl)#prints iterator object location
#print(list(iterl))#prints the remaining list in the iterator object but will affect the loop and loop will not even run as its done iterating here

#print(next(l))#iterator functions works on iterator object

#you can run loop in iterable
for i in iterl:#_next_() fuction is applied implicity therefore does not print object address and prints the next elements
    print(i)

print()
l=[1,2,3,4,5,6,7,8]
iterl=l.__iter__()#same as iter(l)
print(iterl.__next__())
print(next(iterl))
for i in l:
    print(i)
print()

#when you create an iterator of iterator it return itself
l=[1,2,3,4,5,6,7,8]
iterl=l.__iter__()
iterl2=iter(iterl)
print("iterl:",id(iterl),"iterl2",id(iterl2))
for i in iterl2:
    print(i)


#making an custom iterator loop
print()
l=[1,2,3,4,5,6,7,8]

def loop_iterator(l):
    iterator=iter(l)
    try:
        while True:
            print(next(iterator))
    except StopIteration:
        pass
loop_iterator(l)

#iterator is efficient than iterable
from sys import getsizeof
l=[1,2,3,4,5,6,7,8]
iterl=iter(l)
print("l:",getsizeof(l),"iterl:",getsizeof(iterl))
nums=range(1,800000)
print("nums:",getsizeof(nums))
