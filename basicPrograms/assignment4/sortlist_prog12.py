l = list(map(int, input("Enter the numbers in the list separated by comma: ").strip().split(",")))
print(l)

l.sort(key=lambda x:abs(x-50))
print(l)