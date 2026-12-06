class person:
    def __init__(self,name,gen,age):
        self.name=name
        self.gen=gen
        self.age=age

class Publication:
    def __init__(self,no_rp, no_book, no_art):
        self.no_rp=no_rp
        self.no_book=no_book
        self.no_art=no_art
class faculty(person,Publication):
    
    def __init__(self,desig,dept,name,gen,age,no_rp, no_book, no_art):
        super().__init__(name,gen,age)#from person class
        Publication.__init__(self,no_rp, no_book, no_art)
        self.des=desig
        self.dep=dept       
        
    def display(self):
        print("Name of faculty:",self.name)
        print("Age:",self.age)
        print("gender:",self.gen)
        print("Designation:",self.des)
        print("Department:",self.dep)
        print("No of research papers published:",self.no_rp)
        print("No of book chapters published:",self.no_book)
        print("No of articles published:",self.no_art)
        
f1=faculty("HOD","CSE","Subashish","M",67,5,2,7)
f1.display()