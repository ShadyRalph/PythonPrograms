print(int('123'))        # Converts string '123' to integer 123
print(int(12.99))        # Converts float 12.99 to integer 12 (truncates decimal)
print(int('101', 2))     # Converts binary '101' to decimal → 5
print(int('77', 8))      # Converts octal '77' to decimal → 63
print(int('A', 16))      # Converts hexadecimal 'A' to decimal → 10

print(int("75531",8))
#print(int('97', 8))( is not an octal no)
a=complex(1,5)
print(a)#(1+5j)


print(float(5))
print(float('12.34') )

print(range(1,12,3))#return an iterable object 
l=list(range(1,12,3))
print(l)
print(type(l[1]))
l=str(l)
print(l)
print(type(l[1]))


print("False:",bool(0),bool(''),"\nTrue:",bool(-1),bool(5),bool('hello'))

