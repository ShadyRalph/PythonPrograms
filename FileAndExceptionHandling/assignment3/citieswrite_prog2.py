try:
    with open("FileAndExceptionHandling\\TextFiles\\cities.txt","w") as file1:
        city=["Kolkata","Delhi", "Mumbai", "Chennai", "Bengaluru", "Patna", "Lucknow", "Hyderabad", "Gandhinagar" , "Srinagar"]
        for i in city:
            file1.write(i+"\n")
except FileNotFoundError:
    print("Files does not exist")
    
sour=input("Enter source file name that exists: ")
try:
    with open(f"FileAndExceptionHandling\\TextFiles\\{sour}","r") as file2:
        content=file2.read()
        dest=input("Enter destination file name: ")
        if sour == dest:
            raise Exception("Source and Destination cannot be same")
        try:
            with open(f"FileAndExceptionHandling\\TextFiles\\{dest}","w") as file3:
                file3.write(content)
                print("Copied Successfully!!")
        except Exception as e:
            print("Error: ",e)
except FileNotFoundError:
    print("File Not found!!")
except Exception as e:
    print("Error: ",e)


        