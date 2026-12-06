from random import *

l=[]
leng=int(input("Enter the length of the random list:"))
for a in range(leng):
    l.append(randint(1,100))
print("List:",l)
# right_rotate=[]
# right_rotate.append(l[-1])
# right_rotate.extend(l[:-1])
right_rotate=[l[-1]]+l[:-1]  
print("List after rotation:",right_rotate)
