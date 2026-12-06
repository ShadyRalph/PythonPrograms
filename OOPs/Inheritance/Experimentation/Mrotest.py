class A:
    def feature(self):
        print("A")

class B(A):
    def feature(self):
        print("B")

class C(A):
    def feature(self):
        print("C")

class D(B, C):
    pass

d = D()
d.feature()
