def div(a,b):
    print(f"{a}/{b} =",a/b)

def subs(a,b):
    print(f"{a}-{b} =",a-b)

def alter_condition(func):
    def swap(a,b):
        if b>a:
            a,b=b,a
        return func(a,b)
    return swap

divi=alter_condition(div)#basically divi gets initialised to swap which return div func
divi(2,4)#therefore divi(2,4)--> swap(2,4):2<->4 --> div(4,2): 4/2=2.0                     

div=alter_condition(div)
div(3,8)
div(9,5)


subs=alter_condition(subs)
subs(3,8)#subs(2,4)--> swap(3,8):3<->8 --> subs(8,3): 8-3=5   
subs(2,7)
subs(9,5)
#divi(0,4)


    