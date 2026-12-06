#closure function is a function having access to the scope of its parent function
#after parent function has returned
def game(player):
    coins=5
    def playing():
        nonlocal coins
        coins-=1
        if coins>0:
            print(player,"has",coins,"coins left")
        else:
            print(player,"has no coins left")
    return playing
#game() is a higehr order function as it returns a function
john=game("John")
john()
john()
john()
ralph=game("Ralph")
for i in range(6):
    ralph()