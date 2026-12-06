num=1
print(num)
x=[10]
print(x)
x=10,10.23,'hello','world',True
print(x)#x becomes a tuple
x=[10,10.23,'hello','world',True]
print(x)
print()
# x,y=[10,10.23,'hello','world'] #will throw error
x=y=c=v=t=10,10.23,'hello','world',True
print(x,y,c,v,t)#all become tuples
print()


# , after a variable unpacks the list
x,=[10]
print(x)
x,y,c,v,t=10,10.23,'hello','world',True
print(x,y,c,v,t)
x,y,c,v,t=[10,10.23,'hello','world',True]
print(x,y,c,v,t)
x,y,c,v,t={10,10.23,'hello','world',True}
print(x,y,c,v,t)
x,y,c,v,t=(10,10.23,'hello','world',True)
print(x,y,c,v,t)


#swapping numbers
a,b=5,10
print(f"a={a},b={b}")
temp=a
a=b
b=temp
print(f"After Swapping: a={a},b={b}")
a,b=b,a
print(f"After Swapping again: a={a},b={b}")