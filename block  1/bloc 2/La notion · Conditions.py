# pair ou impair
w = int(input("entree nomber:"))
if w % 2 ==0 :
    print(f"{w} et un nmb pair")
else:
    print(f"{w} et un nmb impair")





##age majour et minour 
ag = int(input("your age :"))

if ag>=18 :
    print("majour ")
else:
    print("minour ")





## note 
note = 16
if note >= 10:
    print("Passable")
elif note >= 14:
    print("Bien")



#condition et la contraire 
nt = 14
print(nt>= 0 and nt <= 20 )     


print(nt < 0 or nt > 20  )
