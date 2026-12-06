
class student:
    def __init__(self,n,r):
        self.name=n
        self.roll=r
        
    def show(self):
        print(self.name,self.roll)
    
    class Laptop:
        def __init__(self):
            self.brand="HP"
            self.cpu="i5"
            self.ram=8
        def show(self):
            print(self.brand,self.cpu,self.ram)

#another method of creating inner class object

s1=student("soham",2351009)
s2=student("Karan",2351011)
s1.show()
lap1=s1.Laptop()
lap1.show()

lap2=s2.Laptop()
lap2.brand="Dell"
s2.show()
lap2.show()

