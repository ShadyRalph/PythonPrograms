class A:
    def show(self):
        print("In A show")

class B(A):
    #this show overrides the previous show of A
    def show(self):
        print("In B Show")
        
b=B()
b.show()