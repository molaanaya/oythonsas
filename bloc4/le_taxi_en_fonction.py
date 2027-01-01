def prix_course(compteur, heure):
    if heure<0 or heure>23 :
        return "ereur"
    if heure >=20 or heure<=6 :
        return compteur *1.5
    return compteur
assert prix_course(10,19)==10
assert prix_course(10,20)==15
assert prix_course(10,5)==15
 



# h = int (input("heure :"))
# c = int (input("compteur :"))


# resultat = prix_course(c, h)

# if resultat == "erreur":
#     print(resultat)
# else:
#     print(f"tu dois payer : {resultat}")



# print (f"tu es payer :{prix_course(c,h)}")

