class student:
    cllg="Heritage"
    count=0
    def __init__(self,mark1,mark2,mark3):
        self.m1=mark1
        self.m2=mark2
        self.m3=mark3
    ##instance Methods
    #accessor Method
    def getM1(self):
        return self.m1
    #Mutator MethoD
    def setM1(self,val):
        self.m1=val
        
    def avg(self):
        avg=(self.m1+self.m2+self.m3)/3
        self.av=avg#can create an instance variable in any method
        return avg
    ##Class Methods
    @classmethod
    def info(cls):
        return cls.cllg
    
    ##Static Methods
    @staticmethod
    def display():
        student.count+=1
        print("This is student class and count: ",student.count)
    
    


s1=student(35,40,80)
s2=student(40,34,87)

print(s1.avg())
s1.av=23
print(s1.av)
print(s2.avg())
s2.av=99
print(s2.av)

#print(student.info(student))#when annotation is not given
print(student.info())

#static method calling
student.display()
s1.display()
s2.display()
s2.display()