secret = 37
essais = 0
nombre = None
while nombre != secret:
    nombre = int(input("ton nombre : "))
    essais = essais + 1
    if nombre < secret:
        print("Trop petit")
    else:
        print("Trop grand")
print("bravo, trouve en", essais, "essais")













s= 0 
n = None
while n !=37:
    s= s+1
    n = int (input("entree "))
    if n<37 :
        print(" petit ")
    else:
        print("grand  ")
print (f"bravo tu es {s} essais ")

