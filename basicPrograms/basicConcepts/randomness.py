from random import *
#randint(a,b) both a and b included
print(randint(1,10))
print()
for i in range(5):
    print(randint(1,20))
 
#randrange(a,b);a included but b not included   
print()
for i in range(10):
    print(randrange(1,20))

#uniform(a,b); returns a random number between a and b excluding a and b
print()
for i in range(5):
    print(uniform(2,15))
    
#random();  generates a random value b/w 0 and 1 but excluding 0 and 1
print()
for i in range(10):
    print(random())
    

#choice(L); random choice from a list L
print()
l=["soham","Ralph","Rohan"]
for i in range(5):
    print(choice(l))

    
#shuffle(L); shuffles the sequence of the original list L
print()
l=["North","South","East","West"]
for i in range(5):
    shuffle(l)
    print(l)



