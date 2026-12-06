from random import *
def rps():
    choices={1:'Rock',2:'Paper',3:'Scissors'}
    compwins=0
    playerwins=0
    ties=0
    def playing():
        def begins():
            nonlocal compwins, playerwins,ties
            Wannaplay=True
            while (Wannaplay):
                playerch=int(input("Enter 1 for rock, 2 for paper, 3 for Scissors:"))
                while playerch!=1 and playerch!=2 and playerch!=3:
                    print("Invalid choice!Enter again")
                    playerch=int(input("Enter 1 for rock, 2 for paper, 3 for Scissors:"))
                comp=choices[choice([1,2,3])]
                player=choices[playerch]
                print("Player chose:",player,"\nComputer chose:",comp)
                if player == comp:
                    print("Its a tie")
                    ties+=1
                elif ((player==choices[1] and comp==choices[3]) 
                or (player==choices[2] and comp==choices[1]) or 
                (player==choices[3] and comp==choices[2])):
                    print("Player wins")
                    playerwins+=1
                else:
                    print("Computer wins")
                    compwins+=1
                ch=input("Do you wanna play again(y/n):")
                if ch.upper()=='N':
                    Wannaplay=False

        begins()
        print("Total Player wins:",playerwins)
        print("Total Computer Wins:",compwins)
        print("Total ties:",ties)
    return playing
        
play=rps()
play()
        
    
