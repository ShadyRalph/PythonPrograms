import random as rn
l=[]
for i in range(20):
    l.append(rn.randint(1,9))
print("list:",l)
meanl=sum(l)/len(l)
print("mean:",meanl)

l.sort()
print("sorted list:",l)
n=len(l)
if n % 2== 0:
    medianl=(l[n//2]+l[n//2-1])/2
else:
    medianl=l[n//2]

print("median:",medianl)


count=[]
checked=[]
for i in l:
    if i in checked:
        continue
    checked.append(i)
    count.append(l.count(i))
    
info=dict(zip(checked,count))
#print("Info:",info)
lmode=[]
#print(info.values())
maxval=max(info.values())
for i in info:
    if info[i]==maxval:
        lmode.append(i)
print("mode:",lmode)
    
    
    