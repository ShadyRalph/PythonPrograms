x=1
def func():
    x=12
    print(x)
    
func()
print(x)
print()
#manipulating the global variable
x=1
def func2():
    global x#can't use nonlocal scope to access global variable x
    x=12
    print(x)
func2()
print(x)  
print()

#having local x and manipuating global x
x=1
def func3():
    globals()['x']=2
    x=12
    print(x)
func3()
print(x)  
print()

##manipulation with different scope of x 
#case 1:
x=1
def func4():
    x=12
    def func():
        x=24
        print("inside x:",x)
    func()
    print("outside x:",x)
func4()
print("global x",x)
print()
#case2:
x=1
def func5():
    global x
    x=12
    def func():
        x=24
        print("inside x:",x)
    func()
    print("outside x:",x)
func5()
print("global x",x)
print()
#case3:
x=1
def func6():
    #global x #cant manipulate global through nonloc x in inner function
    x=12
    def func():
        nonlocal x
        x=24
        print("inside x:",x)
    func()
    print("outside x:",x)
func6()
print("global x",x)
print()
#case3:
x=1
def func7():
    global x
    x=12
    def func():
        global x
        x=24
        print("inside x:",x)
    func()
    print("outside x:",x)
func7()
print("global x",x)