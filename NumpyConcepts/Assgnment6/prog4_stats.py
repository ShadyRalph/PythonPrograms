import numpy as np

rows,cols=map(int,input("Enter shape(row,col):").strip().split(","))
m=np.array(list(map(int,input(f"Enter {rows*cols} element in a row with a comma:").strip().split(",")))).reshape(rows,cols)
print(m)
#sorting a 2D array
n=np.sort(m,axis=1)
#print(n)
p=np.sort(n,axis=0)
#print(p)

stats={}
while True:
    ch=int(input("Enter\n 1 for min, 2 for max, 3 for range, 4 for 70th percentile,5 for mean, 6 for median,7 for variance,8 for stdev,any other no. for exit:"))
    if ch==1:
        stats["min"]=np.min(p)
    elif ch==2:
        stats["max"]=np.max(p)
    elif ch==3:
        stats["range"]=np.max(p)-np.min(p)
    elif ch==4:
        stats["70thPercentile"]=np.percentile(p,70)
    elif ch==5:
        stats["mean"]=np.mean(p)
    elif ch==6:
        stats["median"]=np.median(p)
    elif ch==7:
        stats["var"]=np.var(p)
    elif ch==8:
        stats["std"]=np.std(p)
    else:
        break
#print(stats)
for ki in stats:
    print(f"{ki}:",stats[ki],end="  ")