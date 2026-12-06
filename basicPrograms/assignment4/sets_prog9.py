s1=set()
s2=set()
while True:
    print("Press 1 to add integers to the sets")
    print("Press 2 for set operations")
    print("Press 3 to clear both sets")
    print("Press 0 for exit")
    ch=int(input("Enter your choice:"))
    match ch:
        case 0:
                break
        case 1:
                ch1=input("do you want to enter integers in set 1:(y/n)")
                if ch1.lower()=='n':
                    pass
                else:
                    inp=list(map(int,input("Enter the integers in a line:").strip().split(" ")))
                    s1.update(inp)
                
                ch1=input("do you want to enter integers in set 2:(y/n)")
                if ch1.lower()=='n':
                    pass
                else:
                    inp=list(map(int,input("Enter the integers in a line:").strip().split(" ")))
                    s2.update(inp)
                
                print("s1:",sorted(s1))
                print("s2:",sorted(s2))
        case 2:
                while True:
                    print("Press 1 for union of sets")
                    print("Press 2 for intersection of sets")
                    print("Press 3 for set difference")
                    print("Press 4 for symmetric difference in sets")
                    print("Press -1 to go to the main menu")
                    ch2=int(input("Enter your choice:"))
                    match ch2:
                        case -1:
                            break
                        case 1:
                            res=s1.union(s2)
                            print("s1 U s2 =",res)
                        case 2:
                            res=s1.intersection(s2)
                            print("s1 ∩ s2 =",res)
                        case 3:
                            print("1. s1 - s2")
                            print("2. s2 - s1")
                            subch = int(input("Enter your choice: "))
                            if subch == 1:
                                print("s1 - s2 =", s1.difference(s2))
                            elif subch == 2:
                                print("s2 - s1 =", s2.difference(s1))
                            else:
                                print("Invalid choice")
                        case 4:
                            res=s1.symmetric_difference(s2)
                            print("s1 △ s2 =",res)    
                        case _:
                            print("Invalid choice")
        case 3:
                s1.clear()
                s2.clear()
                print("s1:",s1)
                print("s2:",s2)
                        
        case _:
                print("Invalid choice")
                        
    


