import numpy as np
m=np.array(list(map(int,input("Enter 12 element in a row with a comma:").strip().split(",")))).reshape(4,3)
print(m)
cm=np.mean(m,axis=0)
print(cm)
demean=m-cm#m is 4x3 and cm is 1x3 so comparing shapes from right side when we get 4 of m, we also get 1 of cm.Therfore we get 1 therefore the operation satisfies the rules
print(demean)