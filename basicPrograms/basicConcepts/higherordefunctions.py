##Higher order functions are functions that takes a fuction as argument or gives a function as its result
#filter,map,reduce functions are higher order functions

#map(function with multiple arguments,iterable1,iterable2,...) which returns a map object
nums=map(int,"12")
print(nums)
print(list(nums))
nums=list(map(int,"12"))
print(nums)
print()
nums=map(int,'1')
print(nums)#this becomes a map object
print(list(nums))
nums, = map(int, '1')  # note the comma after the variable! #The comma is required to indicate unpacking,
#otherwise Python just assigns the map object to a.
print(nums)
#nums, = map(int, '12')  #this will throw error as unpacking with one variable but having 2 elements from map 
print()

a,b=map(int,"12")
print("a =",a,"b =",b)
print()

c,=map(int,"12".split(" "))
print("c =",c)
print()

print("12".split(" "))#['12']
nums="  3,5,4,25  "
print(nums.strip())#"3,5,4,25" #removes spaces from either side of the string
print(nums.split(","))#['  3', '5', '4', '25  ']
print(nums.strip().split(","))#['3', '5', '4', '25']
print(nums)#"  3,5,4,25  "
num1,num2,num3,num4=map(int,nums.strip().split(","))
print(num1,num2,num3,num4)# 3,5,4,25
print()

nums=[3,5,4,1,10,7,25]
nums.sort()
sqnums=map(lambda x: x*x,nums)
print(sqnums)#map object location
print(list(sqnums))
print()

a = [1, 2, 3]
b = [10, 20, 30]

sums = map(lambda x, y: x + y, a, b)  # function takes 2 arguments
print(list(sums))  # [11, 22, 33]


#fliter(boolean function with exactly one argument,iterable) : filters out the iterable such that the elements 
                                                            # satisfy the condition in the function
nums=[1,2,3,4,5,6,7,8,9,10]
odds=filter(lambda x:x%2!=0,nums)
print(odds)
print(list(odds))
evens=list(filter(lambda x: x%2==0,nums))
print(evens)



#reduce(function with exactly 2 arguments, iterable, initializer): where initializer is the starting value of reduction
from functools import reduce
nums=[1,2,3,4,5,6,7,8,9,10,45,11,23,9,17]
print(sum(nums))
print(sum(nums,10))#since sum(iterable,initializer)

sum1=reduce(lambda acc,cur:acc+cur,nums)
sum2=reduce(lambda acc,cur:acc+cur,nums,10)
print(sum1)
print(sum2)
lst = [6, 5, 4, 3, 2, 1] 
print(f"Result of substraction in list {lst}:",reduce(lambda acc,cur:acc-cur, lst))

names=["soham","rohan R"]
char_count=reduce(lambda acc,cur:acc+len(cur),names,0) #there 1st iteration: acc=0 cur="soham" 
                                                        #hence 0+len(cur)=0+5=5 so [5,"rohan R"] remains
print("Number of characters:",char_count)

str1="My name is shady ralph"
char_count=reduce(lambda acc,cur:acc+len(cur),str1,0)
print("Number of characters:",char_count)

names=[9,"rohan R"]
char_count=reduce(lambda acc,cur:acc+len(cur),names)#not giving an initializer so it starts from 9 only acc=9 cur="rohan R"
print("9+Number of characters=",char_count)


#map vs filter
import random as rn
nums=[rn.randint(1,100) for x in range(20)]
print(nums)
NoMulti = list(map(lambda x: x % nums[0] != 0, nums))
print(NoMulti)
NoMulti = list(filter(lambda x: x % nums[0] != 0, nums))
print(NoMulti)