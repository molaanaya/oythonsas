###1
def double_affiche(x):
    print(x * 2)

def double(x):
    return x * 2

a = double_affiche(4)
b = double(4)
print("a =", a)
print("b =", b, "et b + 1 =", b + 1)
# cause la premier fonction seulement print et la deuxeme est return donc print qui affiche et return qui save la valeur et a en double_affiche qui return pas seullement affiche donc a est none


# 2
def double(x):
    return x * 2

assert double(0) == 0
assert double(4) == 8
assert double(-1) == -2
print("tout va bien")

# 3 

def mention(note):
    if note >20 or note <0 :
        return "ereur"
    elif note >= 16:
        return "tres bien"
    elif note >= 14:
        return "bien"
    elif note >= 12:
        return "assez bien"
    elif note >= 10:
        return "passable"
    else:
        return "non admis"
    
note = float(input("note : "))
print(mention(note))
