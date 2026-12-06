roll=[]
for a in range(1,26):
    roll.append(a)
#print(roll)
try:
    with open("basicPrograms\\assignment4\\Textfiles\\student.csv","r") as f:
        namecont=f.read()
except FileNotFoundError:
    print("File not found")
except Exception:
    print("An unexpected error occured")

namelist=list(map(str,namecont.strip().split("\n")))
#print(namelist)

student=dict(zip(roll,namelist))
print(student)
for key in student: 
    print(key,":",student[key])


