from re import findall,search

txt="Hello hello students of CSE2025"
print(sorted(findall(r'[a-m]',txt)))
print(findall(r'[^a-m\sA-Z]',txt))
print(findall(r'[0-9]',txt))
print("Index range: ",search(r'he..o',txt).start(),"-",search(r'he..o',txt).end())
print("Index range: ",search(r'he.*o',txt).start(),"-",search(r'he.*o',txt).end())
print("Index range: ",search(r'He.+o',txt).start(),"-",search(r'He.+o',txt).end())
print("Index range: ",search(r'He..o',txt).start(),"-",search(r'He..o',txt).end())