f=open("basicPrograms\\FileAndExceptionHandling\\TextFiles\\cities.txt","r")
print(f)
print(f.read())#reads evrything in the file and the file pointer points to the end of file
print()
f=open("basicPrograms\\FileAndExceptionHandling\\TextFiles\\cities.txt","r")
print(f.readline())#prints one line and moves the pointer to the next line
print(f.readline(),f.readline())
print(f.readline(4))#prints only 4 characters from the line and the pointer points to the next character

print(f.readlines(20))#Read enough complete lines to reach about 20 bytes; may read more to finish lines in the buffer.
print(f.readlines())#prints the list of remaining lines 

f=open("basicPrograms\\FileAndExceptionHandling\\TextFiles\\test.txt","w")#creates the file and overwrites on the file
f.write("hello")

f=open("basicPrograms\\FileAndExceptionHandling\\TextFiles\\test.txt","a")#appends the data in this mode
f.write(" world")

#copying data from one file to another
f=open("basicPrograms\\FileAndExceptionHandling\\TextFiles\\cities.txt","r")

f1=open("basicPrograms\\FileAndExceptionHandling\\TextFiles\\test2_copy.txt","w")
for data in f:
    f1.write(data)


f=open("basicPrograms\\FileAndExceptionHandling\\TextFiles\\image.png","rb")#to read and write image data we need to 
#                                                                               open the files in binary read and binary write mode
f1=open("basicPrograms\\FileAndExceptionHandling\\TextFiles\\test3_image.png","wb")
for i in f:
   # print(i) # all the binary data of the image is displayed
   f1.write(i)