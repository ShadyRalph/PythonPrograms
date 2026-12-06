from re import search,sub
with open('basicPrograms\\assignment5\\textFiles\\test.txt','r') as f:
    with open('basicPrograms\\assignment5\\textFiles\\dest.txt','w') as f2:
        for line in f:
            if search(r'\AThis',line):
                f2.write(sub('\AThis','That',line))