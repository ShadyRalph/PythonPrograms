class A:
    def __init__(self):
        print("In A Init")
    def feature1(self):
        print("Feature 1-A working")
    def feature2(self):
        print("Feature 2-A working")
    
class B:
    def __init__(self):
        print("In B Init")
    def feature1(self):
        print("Feature 1-B working")
    def feature2(self):
        print("Feature 2-B working")

class C(A,B):
    def __init__(self):
        super().__init__() 
        B.__init__(self)
        print("In C Init")
    def feature5(self):
        print("Feature 5 working")  
    def feat(self):
        super().feature1() 
a1=A()
a1.feature1()
a1.feature2()
print()
b1=B()
b1.feature1()
b1.feature2()
print()
c1=C()
c1.feature1()
c1.feature2()
c1.feature5()
c1.feat()