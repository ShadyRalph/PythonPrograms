from random import *

def Unique_List(l):
    res=[]
    for i in l:
        count=0
        for j in l:
            if i==j:
                count+=1
        if count==1:
            res.append(i)
        else:
            continue
    return res
        
def duplicate_dict(l):
    checked=[]
    repele=[]
    repcount=[]
    for i in l:
        if i in checked:
            continue
        checked.append(i)
        count=0
        for j in l:
            if i==j:
                count+=1
        if count==1:
            continue
        else:
            repele.append(i)
            repcount.append(count)
    res=dict(zip(repele,repcount))
    return res

def createUnique():
    l=set()
    for i in range(20):
        l.add(randint(1,9))
    return list(l) #to greturn a list
        
l=[]
for i in range(20):
    l.append(randint(1,9))
print("List:",l)

uq=Unique_List(l)
print("Unique elements in the list:",uq)

rep=duplicate_dict(l)
print("Duplicate elements are:",rep)

genuq=createUnique()
print("List of unique elements:",genuq)
