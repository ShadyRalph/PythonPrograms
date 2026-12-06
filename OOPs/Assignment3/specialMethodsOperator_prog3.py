from math import sqrt
class Point:
    def __init__(self,x=0,y=0):
        self.x=x
        self.y=y
    def __str__(self):
        return f"Point({self.x},{self.y})"
    
    
    
    def __add__(self,other):
        if(isinstance(other,Point)):
            return Point(self.x+other.x,self.y+other.y)
        elif(isinstance(other,(int,float))):
            return Point(self.x+other,self.y+other)
        else:
            return NotImplemented
        
        
    def __sub__ (self,other):
        if(isinstance(other,Point)):
            return Point(self.x-other.x,self.y-other.y)
        elif(isinstance(other,(int,float))):
            return Point(self.x-other,self.y-other)
        else:
            return NotImplemented
        
    def __mul__(self,other):
        if(isinstance(other,Point)):
            return Point(self.x*other.x,self.y*other.y)
        elif(isinstance(other,(int,float))):
            return Point(self.x*other,self.y*other)
        else:
            return NotImplemented 

    def __truediv__(self,other):
        if(isinstance(other,Point)):
            return Point(self.x/other.x,self.y/other.y)
        elif(isinstance(other,(int,float))):
            return Point(self.x/other,self.y/other)
        else:
            return NotImplemented
        
    def __floordiv__(self,other):
        if(isinstance(other,Point)):
            return Point(self.x//other.x,self.y//other.y)
        elif(isinstance(other,(int,float))):
            return Point(self.x//other,self.y//other)
        else:
            return NotImplemented
    def __pow__(self,other):
        if(isinstance(other,Point)):
            return Point(self.x**other.x,self.y**other.y)
        elif(isinstance(other,(int,float))):
            return Point(self.x**other,self.y**other)
        else:
            return NotImplemented

#comparision based
    def mag(self):
        return sqrt(self.x**2+self.y**2)

    def __lt__ (self,other):
        if(isinstance(other,Point)):
            return self.mag()<other.mag()
        else:
            return NotImplemented
    
    def __eq__ (self,other):
        if(isinstance(other,Point)):
             return self.mag()==other.mag()
        else:
            return NotImplemented
    def __ne__(self, other):
        if(isinstance(other,Point)):
            return self.mag()!=other.mag()
        else:
            return NotImplemented
        
    def __gt__ (self,other):
        if(isinstance(other,Point)):
             return self.mag()>other.mag()
        else:
            return NotImplemented
    def __le__(self,other):
        if(isinstance(other,Point)):
             return self.mag()<=other.mag()
        else:
            return NotImplemented
    def __ge__(self,other):
        if(isinstance(other,Point)):
             return self.mag()>=other.mag()
        else:
            return NotImplemented
        
p1=Point(3,4)
p2=Point(5,7)

print(p1)
print(p2)

print(p1+p2)

print(p1-p2)

print(p1*p2)

print(p1/p2)

print(p1//p2)

print(p1**p2)

print(p1.mag())
print(p2.mag())

print(p1>p2)

print(p1>=p2)

print(p1<p2)

print(p1<=p2)

print(p1==p2)

print(p1!=p2)



