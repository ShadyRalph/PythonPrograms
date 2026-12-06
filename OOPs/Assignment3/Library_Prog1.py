class Library:
    noBooks=0
    noUsers=0
    totalPr=0.0
    def __init__(self,Book=None,User=None,Price=0.0):
        self.book=Book
        self.usrname=User
        self.bkprc=Price
        if(Book!=None and Price!=0.0):
            Library.noBooks+=1
            Library.totalPr+=self.bkprc
        if(User!=None):  
            Library.noUsers+=1
    def BookDetails(self):
        if self.book != None:
            print("Book Name:",self.book)
            print("Book Price:",self.bkprc)
    def UserDetails(self):
        if self.usrname != None:
            print("User name:",self.usrname)
    @classmethod
    def summary(cls):
        print("Total no. of books:",cls.noBooks)
        print("Total price of books:",cls.totalPr)
        print("Total no. of users:",cls.noUsers)
        

print("Input Library Data:")
books=[]
users=[]
while(True):
    ch=int(input("Press 1 for Book entry / 2 for User entry/3 for Book Details/4 for user Details /5 for Library summary /0 for exit:"))
    if ch==1:
        book=input("Enter Book name:")
        price=float(input("Enter book Price:"))
        bk=Library(Book=book,Price=price)
        books.append(bk)
    elif ch==2:
        name=input("Enter user name:")
        usr=Library(User=name)
        users.append(usr)
    elif ch==3:
        for b in books:
            b.BookDetails()
    elif ch==4:
        for ur in users:
            ur.UserDetails()
    elif ch==5:
        Library.summary()
    elif(ch==0):
        break
    else:
        print("Invalid choice!! Enter again")