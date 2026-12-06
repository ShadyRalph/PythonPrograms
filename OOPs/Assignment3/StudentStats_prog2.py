class student:
    cllg="Heritage"
    totStud=0
    def __init__(self,stid=0,name=None,m1=0,m2=0,m3=0):
        self.stid=stid
        self.name=name
        self.m1=m1
        self.m2=m2
        self.m3=m3
        if name != None:
            student.totStud+=1
        
            
    def Avg_grade_calc(self):
        self.average=(self.m1+self.m2+self.m3)/3
        if(self.average>=90):
            self.grade='O'
        elif (self.average <90 and self.average >=80):
            self.grade='A'
        elif(self.average <80 and self.average >=70):
            self.grade='B'
        elif(self.average <70 and self.average >=60): 
            self.grade='C'
        elif(self.average <60 and self.average >=50): 
            self.grade='D' 
        else: 
            self.grade='F'
    def display(self):
        print(f"{self.stid:<6}{self.name:<10}{self.m1:<6}{self.m2:<6}{self.m3:<6}{self.average:<10.2f}{self.grade:<2}")
    
    

stud=[student(1,'AAA',67,78,98),student(2,'BBB',99,89,98),student(3,'CCC',78,79,94),student(4,'DDD',97,78,88),
      student(5,'EEE',77,88,91)]

for st in stud:
    st.Avg_grade_calc()
    
print("College name:",student.cllg)
print("Total students:",student.totStud)
print(f"{'stid':<6}{'name':<10}{'sub1':<4}  {'sub2':<4}  {'sub3':<4}  {'average':<5}  {'grade':<2}")# :<num means to give num no. of spaces
for st in stud:
    st.display()

        