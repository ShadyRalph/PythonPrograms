#l.sort()
l=["soham","ralph","Sir arijit","tyron","python","aman","arijit singh","apoorva"]
print(l)
l.sort()
print(l,"\n")


l=["soham","ralph","Sir arijit","tyron","python","aman","arijit singh","apoorva"]
print(l)
l.sort(reverse=True)
print(l,"\n")

#Sorted(arr)
t=("soham","ralph","Sir arijit","tyron","python","aman","arijit singh","apoorva")
print(t)
#t.sort()#doesn't work on tuples
t=sorted(t)
print(t,"\n")

t=("soham","ralph","Sir arijit","tyron","python","aman","arijit singh","apoorva")
print(t)
#t.sort()#doesn't work on tuples
t=sorted(t,reverse=True)
print(t,"\n")

l=["soham","ralph","Sir arijit","tyron","python","aman","arijit singh","apoorva"]
print(l)
l.sort(key=len,reverse=True)
print(l,"\n")


l=[("soham","A",88),
   ("ralph","B",78),
   ("rohan","F",38),
   ("aman","O",96),
   ("suman","C",64)]
print(l)
l.sort()
print(l,"\n")

#sort(key=function(each element on the list))
l=[("soham","A",88),
   ("ralph","B",78),
   ("rohan","F",38),
   ("aman","O",96),
   ("suman","C",64)]
print(l)
l.sort(key=lambda iterable: iterable[2],reverse=True)
print(l,"\n")


