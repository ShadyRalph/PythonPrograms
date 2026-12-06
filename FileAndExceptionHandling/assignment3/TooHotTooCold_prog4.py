class TooHot(Exception):
    def __init__(self,msg):
        super().__init__(msg)
class TooCold(Exception):
    def __init__(self,msg):
        super().__init__(msg)
try:
    temp=float(input("Enter temperature: "))
    if(temp>40):
        raise TooHot(f"{temp} degrees is too hot")
    elif temp<20:
        raise TooCold(f"{temp} degrees is too cold")
    else:
        print(temp,"degrees is normal")
except Exception as e:
    print(e)
        
    