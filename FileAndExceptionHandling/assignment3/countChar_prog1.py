try:
    file=open("basicPrograms\\FileAndExceptionHandling\\TextFiles\\cities.txt","r")
    content=file.read()
except FileNotFoundError:
    print("File not found")
    file.close()
except Exception:
    print("An unexpected error occured")
    file.close()

#noOflines=content.count("\n")+1
#OR
noOflines=0
with open("basicPrograms\\FileAndExceptionHandling\\TextFiles\\cities.txt","r") as f:
    for line in f:
        noOflines+=1
totalchar=len(content)#-content.count("\n")#to count w/o the new 
print("No. of lines:",noOflines,"\nTotal characters in the file:",totalchar)
file.close()#have close file if not using "with open()"