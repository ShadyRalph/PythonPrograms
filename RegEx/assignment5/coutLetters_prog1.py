def count_letters(str1):
    dic={}
    for ch in str1:
        if ch not in dic:
            dic[ch]=1
        else:
            dic[ch]+=1
    return dic

S=input("Enter a String: ")
d=count_letters(S)
print(d)