from pandas import *
df=DataFrame({"A":[1,2,3,4,5],"B":[4,5,6,7,8]})
print(df)
df["C"]=df["A"]+df["B"]
print(df)
df["D"]=df["A"]-df["B"]
print(df)
df["E"]=df["A"]*df["B"]
print(df)
df["F"]=df["B"]//df["A"]
print(df)

df=DataFrame({"A":[1,2,3,4,5],"B":[4,5,6,7,8]})
print(df)
df["Python"]=df["A"]<=3
print(df)
df["Python_1"]=df["B"]>=7
print(df)