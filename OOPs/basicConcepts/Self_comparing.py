class Computer:
    def __init__(self):
        self.name=""
        self.age=""
    def update(self):
        self.age=33
    def compare(self,other):
        if self.age==other.age:
            return True
        else:
            return False
comp1=Computer()
comp2=Computer()
print("Location of comp1: ",id(comp1))
print("Location of comp2: ",id(comp2))

comp1.name="Ralph"
comp1.age=22

comp2.name="Soham"
comp2.age=23

print(comp1.name,comp1.age)
print(comp2.name,comp2.age)

comp2.update()
print(comp2.name,comp2.age)

if comp1.compare(comp2):
    print("They are of same age")
else:
    print("They are of different age")
