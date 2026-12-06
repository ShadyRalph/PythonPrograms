nums=[1,2,3,4,5]
print(nums)
print(type(nums))#<class 'list'>
print(id(nums))#2401494046976
print(type(nums[0]))#<class 'int'>
print(type(nums[0:]))#<class 'list'> same as print(type(nums))

l=[1,4,7,8,10,9,6]
#slicing: sequence  L[start:stop(upper bound):step];by default step is +1
print(l[0:5])
print(l[0:6])
print(l[1:])
print(l[-1:2])#shows empty list as impossible to reach 2 as -1 is actually index 6 and by deafult step is +1 so 6+1=7 which goes out of bound of the list
print(l[-1:2:-1])#now step is -1 so 6->5(=6-1)->4->3
print(l[0:-1])
print(l[-1])#6 not [6] as python sees it as accesing a single element 
print(l[0],"&",l[-7],"are same index")
print(l[:])#prints from 0 to last index
print(l[-1:-8])#[]
print(l[::]) #gap of 0 i.e all the values will be printed
print(l[::2]) #gap of 2 i.e values with difference of 2 in index will be printed
print("reversed",l[::-1])#gap of -1 will mean reversing the list does the same thing as l.reverse()
print("reversed: ",l[-1::-1])#starts from -1 index i.e last element and then print with a gap of -1
print(l[-1::])#this means it will start at -1 index and end at last index too therefore only the last element is only printed
#and the above will be printed as [6] not 6 as python sees it as printing a sequence 


val=[10,8.9,"Soham",'c']
print(val)
print(val[0:4]) ##same as only val
print(val[0:3])
print(val[-1:-3:-1]*4)#repetition
print()
names=["soham","Ralph","Aman","Sohail"]
mil=[nums,names]#combines two list to form one list
print(mil)#[[1, 2, 3, 4, 5], ['soham', 'Ralph', 'Aman', 'Sohail']]

mil2=list(zip(nums,names))#combines each tuple of one list to the respective tuple of another list
print(mil2)#[(1, 'soham'), (2, 'Ralph'), (3, 'Aman'), (4, 'Sohail')]

mil3=nums+names#concatenates two lists like string
print(mil3)#[1, 2, 3, 4, 5, 'soham', 'Ralph', 'Aman', 'Sohail']
print()
##list functions
nums.append(89)
print(nums)

nums.pop()
print(nums)
nums.pop(3)
print(nums)

del nums[2:]
print(nums)

nums.extend([23,67,89,11])
print(nums)

print("Max: ",max(nums))
print("Min: ",min(nums))
print("Sum of all the values: ",sum(nums))


nums2=sorted(nums)#without modifying the original list
print("Original list: ",nums)
print("Sorted list in Ascending order: ",nums2)

nums2=sorted(nums,reverse=True)#In descending order
print("Original list: ",nums)
print("Sorted list in Descending order: ",nums2)

nums.sort()#Modifues the original list returns None, fuctions that directly manipulate the original list return None
print("Sorted list in Ascending order: ",nums)

nums.sort(reverse=True)#in Descending order
print("Sorted list in Descending order: ",nums)


#input to list
l=[]
for i in range(0,5):
    ch=int(input("Enter an integer: "))
    l.append(ch)
print(l)
    
    