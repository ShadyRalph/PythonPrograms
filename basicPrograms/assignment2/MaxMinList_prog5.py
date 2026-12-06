def max_min(l,n):
    max=min=l[0]
    for i in range(0,n):
        for j in range(0,n):
            if(max<l[i]):
                max=l[i]
            if(min>l[i]):
                min=l[i]
    print("Max =",max,"Min =",min)
    
    
l=[]
n=int(input("Enter size of list: "))
for i in range(0,n):
    num=int(input("Enter a number: "))
    l.append(num);
max_min(l,n)    

