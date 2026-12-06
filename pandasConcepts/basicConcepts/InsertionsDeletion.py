from pandas import *
#insertion
df=DataFrame({"A":[1,2,3,4,5],"B":[4,5,6,7,8]})
print(df)
df.insert(1,"sumOfA&B",df["A"]+df["B"])
print(df)

df["python"]=df["A"][:3]
print(df)

#delete
df.pop("B")
print(df)
del df["python"]
print(df)