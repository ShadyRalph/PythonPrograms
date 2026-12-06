from re import search

with open('basicPrograms\\assignment5\\textFiles\\file1.txt','r') as f:
    line_count=0
    for line in f:
        if search(r'(for|def)\s',line):
            line_count+=1
    print("Total no of lines containing def or for in the file:",line_count)