import oracledb as odb
emp=[]
cust=[]
with odb.connect(user="C##BANK",password="bank",dsn= 'ShadyRalph/XE') as connection:
    with connection.cursor() as cursor:
        sql="""select emp_id,emp_name,addr from employee"""
        for i in cursor.execute(sql):
            emp.append(i)
        sql="""select custid,custname from customer"""
        for i in cursor.execute(sql):
            cust.append(i)
            
print(emp)
emp.sort(key=lambda empele:empele[0])
print(emp)
print(emp[0])
for i in range(len(emp)):
    print(emp[i][1])
    
print(cust)
cust.sort(key=lambda cusele:cusele[0])
print(cust)