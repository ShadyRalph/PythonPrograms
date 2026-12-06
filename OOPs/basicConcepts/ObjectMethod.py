class Computer:
    def __init__(self):
        print("init constructor called")
    def config(self):
        print("i5, 16gb,1Tb")
    
x='8'
print(type(x))

comp1=Computer()
print(type(comp1))
#Computer.config()#gives error
Computer.config(comp1)
#or simply
#comp1.config()
comp2=Computer()
comp2.config()





