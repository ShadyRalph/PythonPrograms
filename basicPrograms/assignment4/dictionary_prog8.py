student={9:"soham",8:"ralph",1:"rohan",4:"Gohan",6:"karan"}
print("Initial student dictionary:",student)
key=int(input("Enter the key you want to search for:"))
while key not in student:
    key=int(input("Wrong key!!Enter the key again:"))
print("Value:",student[key])

key,val=map(str,input("Enter new key and student name with a comma respectively:").strip().split(","))
student.update({int(key):val})
print(student)

key=int(input("Enter the key you want to delete:"))
while key not in student:
    key=int(input("Wrong key!!Enter the key again:"))
del student[key]
print(student)

key=int(input("Enter the key whose value you want to change:"))
while key not in student:
    key=int(input("Wrong key!!Enter the key again:"))
student[key]=input("Enter the name of the student:")
print(student)

k=0
for i in student:
    print(i,student[i])
    
print("Length of the student dictionary:",len(student))