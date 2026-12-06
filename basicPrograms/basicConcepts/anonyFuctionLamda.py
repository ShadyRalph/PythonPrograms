##functions are objects in python

#therefore assigning a lambda function to a variable will mean 
#that variable is a function as well
square=lambda num: num * num#same as def square(num): return num*num
print("Square of 5:",square(5))

sum=lambda a,b: a+b #same as def sum(a,b): return a+b
print("Sum of 5 and 6:",sum(5,6))

##lambda inside a function
def addtwonums(x):
    return lambda num:num+x 
#same as 
#def addtwonums(num): 
#   def add(x):
#       nonlocal num 
#       return num+x 
# return add
#addtwonums(x) is a higehr order function as it returns a function


print(addtwonums(20))#return the function object location
addwithtwenty=addtwonums(20)
print(addwithtwenty(5))
addwten=addtwonums(10)
print(addwten(7))
print()











