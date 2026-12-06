import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(np.add(a, b),"same as",a+b,"\n")
print(np.subtract(a, b),"same as",a-b,"\n")
#print(dir(np))#list all the functions in the module
#print(help(np))#gives description of the module/function
print(np.mod(a,b),"\n\n",
np.power(a,2),"\n\n",
np.sqrt(a),"\n\n",
np.exp(a),"\n\n",
np.log(a),"\n",)

