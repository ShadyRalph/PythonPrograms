import sys
a=sys.argv[1]
b=sys.argv[2]
print("Are",a,"and",b," equal?",a==b)
print("Are",a,"and",b," not equal?",a!=b)
print("Is",a," greater than ",b,"?",a>b)
print("Is",a," less than ",b,"?",a<b)
print("Is",a," greater than or equal to ",b,"?",a>=b)
print("Is",a," less than or equal to ",b,"?",a<=b)
print("Is Location of",a,"same as",b,"?",a is b)
print("Is Location of",a,"not same as",b,"?",a is not b)
print("Is",a,"present in",b,"?",a in b)
print("Is",a,"not present in",b,"?",a not in b)