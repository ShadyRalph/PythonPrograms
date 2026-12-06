from math import sqrt
class student:
    def __init__(self,x=None,y=None):
        self.x=x
        self.y=y
        
    def __str__(self):
        return f"x={self.x}, y={self.y}"
    
    def __add__(self,other):
        if(isinstance(other,student)):
            return student(self.x+other.x,self.y+other.y)
        elif(isinstance(other,(int,float))):
            return student(self.x+other,self.y+other)
        elif(isinstance(other,(str))):
            return student(str(self.x)+other,str(self.y)+other)
        else:
            return NotImplemented
        
    def __sub__ (self,other):
        if(isinstance(other,student)):
            return student(self.x-other.x,self.y-other.y)
        elif(isinstance(other,(int,float))):
            return student(self.x-other,self.y-other)
        elif(isinstance(other,(str))):
            return student(str(self.x).replace(other, ""), str(self.y).replace(other, ""))
        else:
            return NotImplemented
    def __mul__ (self,other):
        if(isinstance(other,student)):
            return student(self.x*other.x,self.y*other.y)
        elif(isinstance(other,(int,float))):
            return student(self.x*other,self.y*other)
        else:
            return NotImplemented
    def __truediv__(self,other):
        if isinstance(other,student):
            return (self.x/other.x,self.y/other.y)#(0.835820895522388, 1.6181818181818182) a tuple is returned without student
        elif isinstance(other,(int,float)):
            return student(self.x/other,self.y/other)#in this format x=18.666666666666668, y=29.666666666666668,it returns a student object 
        else:
            return NotImplemented
s1=student(56,89)
s2=student(67,55)
print(s1)
print(s2)

print(s1+s2)
print(s1+5)

print(s1-s2)
print(s2-s1)
print(s2-s2)

print(s1*s2)

print(s1/s2)
print(s1/3)
