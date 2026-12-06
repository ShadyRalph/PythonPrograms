class car:
    #static class variables
    wheels=4
    
    def __init__(self):#instance variable
        self.mil=10
        self.com="BMW"
    
c1=car()
c2=car()
c1.mil=20
c2.com="Benz"

c2.color="red"#creates an instance variable only for this object

car.wheels=6
c2.wheels=4#creates an instance variable 'wheels' which overrides the class variable 'wheels'

print(c1.mil,c1.com,c1.wheels)
print(c2.mil,c2.com,c2.wheels,c2.color)