data={1:"soham",2:"rohan",5:"Ralph"}
print(data)
print(data[5])
print(data[2])
print(data[2][0],data[2][1])#r o
print(data[1][0:])#soham
for ch in data[1]:
    print(ch,end=" ")
print()#s o h a m
#print(data[3])#gives error as no key called 3 is there

#safer approach
print(data.get(1))
print(data.get(3))#gives None but no error
print(data.get(3,"Not found"))
print(data.get("soham"))#returns None as soham is not the key


keys=["soham","ralph",'karan','rohan']
vals=['python','java','R','C++']
print(zip(keys,vals))# returns a zip object
data2=dict(zip(keys,vals))
print(data2)

print(data2.get("soham"))
print(data2.get("Ritesh"))#returns None as there is no key call Ritesh
print()

#adding data to dictionary
data2.update({'mohak':'React'})
data2['ritesh']='C'
print(data2)
print()

#deletion of data from dictionary
del data2['ralph']
print(data2.pop('mohak'))#React
print(data2.popitem())#('ritesh', 'C')#pops the last element
print(data2)#{'soham': 'python', 'karan': 'R', 'rohan': 'C++'}
data2.clear()
print(data2)#{}
print()


prog={'JS':'Atom','C#':'VS','Python':['Pycharm','Sublime','Idle','VS'],'Java':{'JSE':['Netbeans','BlueJ','VS'],'JEE':'Eclipse'}}
print(prog)
print(prog['JS'])
print(prog['Python'])
print( prog['Python'][3] ) #VS

print(prog['Java'])

print(prog['Java']['JSE'])
print(prog['Java']['JSE'][0])#Netbeans

print(prog['Java']['JEE'])#Eclipse
print(prog['Java']['JEE'][0])#E
print(prog['Java']['JEE'][1])#c #each letter will be indexed here
print(prog['Java']['JEE'][0:])#same as print(prog['Java']['JEE'])#Eclipse

print(prog.keys())
print(prog.values())
print(prog.items())