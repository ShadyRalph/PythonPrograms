x=5
x="Soham"

class Pycharm:
    def execute(self):
        print("Pycharm")
        print("Compiling")
        print("Running")
        
class MyEditor:
    def execute(self):
        print("MyEditor")
        print("Spell Check")
        print("Compiling")
        print("Running")
        
        
class Laptop:
    def code(self,ide):
        ide.execute()
        
ide=Pycharm()
lap=Laptop()
lap.code(ide)
print()
ide=MyEditor()
lap.code(ide)

#both Pycharm and MyEditor can be passed to lap.code() because both have a execute() method,
# even though they are completely different types.