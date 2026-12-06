
def square(num):
    n=1
    while(n<=num):
        yield n*n
        n+=1

num=int(input("Enter the the length of the generator sqauares:"))
iterator=square(num)
for i in iterator:
    print(i)