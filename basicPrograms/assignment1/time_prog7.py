sec=int(input("Enter seconds: "))
hour=int(sec/3600)
sec=sec%3600
min=int(sec/60)
sec=sec%60
print("Time: ",hour,":",min,":",sec)