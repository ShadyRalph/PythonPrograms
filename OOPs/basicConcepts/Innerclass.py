class student:
    def __init__(self,n,r):
        self.name=n
        self.roll=r
        self.lap=self.Laptop()#creating object of inner class inside the outer class
        
    def show(self):
        print(self.name,self.roll)
        self.lap.show()
    
    class Laptop:
        def __init__(self):
            self.brand="HP"
            self.cpu="i5"
            self.ram=8
        def show(self):
            print(self.brand,self.cpu,self.ram)
            


s1=student("soham",2351009)
s2=student("Karan",2351011)
s1.show()

lap2=student.Laptop()#creating object of inner class outside of the outer class
lap2.brand="Dell"
s2.show()
s2.lap=lap2
s2.show()

