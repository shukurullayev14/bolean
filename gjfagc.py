#1
a=int(input("son yozing"))
b=int(input("son yozing"))
if a>b:
    print(f"tepasidegi{a}kata")
elif a<b:
    print(f"pasidegi{b}kata")
else:
    print("ikalasi teng")
#2
son1=int(input("yoshingizni kiriting"))
if son1>18:
    print("siz pasport olishingiz mumkun")  
elif son1<18:
    print("siz hali detskiy bolib yuring")
    #3
sa=int(input("son yozing"))
sd=int(input("son yozing"))
if 0<sa and sd>0:
    print(True)
else:
    print(False)
#4
ism=input("ismingizni kiriting")
if ism == "ali":
    print("sizning ismingiz ",ism)
else:
    print("siz hali yoshsiz")
#5
u=int(input("son kiriting"))
uc=int(input("son kiriting"))
uch=int(input("son kiriting"))
b=uch+uc+u
print(b//3)