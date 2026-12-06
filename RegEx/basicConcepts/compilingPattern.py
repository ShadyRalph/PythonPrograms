from re import compile
str = "examination"
pattern = compile("a\w\w\w")
print(pattern.findall(str))
print(pattern.sub("yyy", str))
print(pattern.split(str))