from re import search
psw=input("Enter Password:")
errors=[]
if len(psw)<8:
    errors.append('Length of the password must be atleast 8')
if not search(r'[a-z]',psw):
    errors.append('Must contain a small letter')
if not search(r'[A-Z]',psw):
    errors.append('Must contain a Capital letter')
if not search(r'[0-9]',psw):
    errors.append('Must contain a digit')
if not search(r'[\W]',psw):
    errors.append('Must contain a special character')
if search(r'\s',psw):
    errors.append("Can't contain white space")
if len(errors)>0:
    for er in errors:
        print(er)
    print("Invalid Password!!")
else:
    print("Valid Password!!")