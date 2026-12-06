from numpy import *
while True:
    ranarr=random.normal(0.5,0.2,(2,3))
    print(ranarr)

    ones1=ones((2,3))
    print(ones1)
        
    boolarr = ranarr > 0.5
    print(boolarr)
    print("Shape of boolarr:",boolarr.shape)
        
    newarr=ones1[boolarr]
    print(newarr)
    print("Shape of newArr:",newarr.shape)
    
    ch=input("Do you want to run again?(y/n):")
    if ch.lower()=='n':
        print("Exiting...")
        break
    
    
    