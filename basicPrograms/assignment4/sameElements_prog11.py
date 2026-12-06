l = list(map(int, input("Enter the numbers in the list separated by space: ").strip().split()))
print(l)
checked=[]
repEleInd={}
for i in l:
    if i in checked:
        continue
    checked.append(i)
    ind=[]
    count=0
    for j in range(len(l)):
        if i == l[j]:
            ind.append(j)
            count+=1
    if count>1:
        repEleInd.update({i:ind})#list of indices against one key 

for key in repEleInd:
    print(key,":",repEleInd[key])
