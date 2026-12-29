prix = float(input("prix  : "))
heure = int(input("heure : "))

if prix < 0 or heure < 0 or heure > 23:
    print("erreur : prix ou heure invalide")
else:
    if heure >= 20 or heure < 6:
        prix = prix * 1.5
    print(f"a payer : {prix:.2f} DH")



