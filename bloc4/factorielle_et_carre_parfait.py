def factorielle(n):
    produit = 1
    for i in range(1, n + 1):
        produit = produit * i
    return produit
q = int (input())
print (factorielle(q))

def est_carre_parfait(nombre):
    for i in range(nombre ):
        if i * i == nombre:
            return True
    return False
d = int (input())
print (est_carre_parfait(d))














# def carer():
#     n = int(input())
#     a= int ()
#     if n == a*a :
#         return True
#     else :
#         return False

