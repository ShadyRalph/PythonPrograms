class Employee:
    no_of_employee=0
    def __init__(self,name=None,desig=None,sal=0.0):
        self.name=name
        self.desg=desig
        self.sal=sal
        if(name!=None):
            Employee.no_of_employee+=1
    
    def display(self):
        print(f"{self.name:<10}{self.desg:<10}{self.sal:<10}")
        
    @classmethod
    def totalEmp(cls):
        print("Total no. of employees:",cls.no_of_employee)



emp=[]
while(True):
    ch=int(input("Enter 1 to fill in Employee Details / 2 for viewing details / 0 to exit:"))
    if(ch==1):
        name=input("Enter name:")
        desig=input("Enter Designation:")
        sal=float(input("Enter Salary:"))
        e=Employee(name,desig,sal)
        emp.append(e)
    elif ch==2:
        Employee.totalEmp()
        print(f"{'name':<10}{'desg':<10}{'salary':<10}")
        for i in emp:
            i.display()
    elif ch==0:
        break
    else:
        print("Invalid Input!!Enter again")