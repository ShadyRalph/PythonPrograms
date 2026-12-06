class Computer:
    def __init__(self):
        print("init constructor called")
        
    def __init__(self,cpu,ram):#will override the defailt init 
        print("Parameterised init consructor called")
        self.cpu=cpu
        self.ram=ram
    def config(self):
        print(self.cpu,self.ram,"1Tb")
    

comp1=Computer("i5","16gb")
comp2=Computer('Ryzen7',"8gb")
print("Location of comp1: ",id(comp1))
print("Location of comp2: ",id(comp2))
comp1.config()
comp2.config()





