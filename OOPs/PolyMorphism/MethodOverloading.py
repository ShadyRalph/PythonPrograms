class student:
    def __init__(self,x=0,y=0):
        self.x=x
        self.y=y
        
    def sum(self,a=None,b=None,c=None):
        s=0
        if(a!=None and b!=None and c!=None):
            s=a+b+c
        elif(a!=None and b!=None):
            s=a+b
        else:
            s=a
        return s
    
s1=student(5,6)
print(s1.sum(6,7,8))
print(s1.sum(6,7))
print(s1.sum(6))

#direct function overloading is not possible in python but through function call method overloading is possible