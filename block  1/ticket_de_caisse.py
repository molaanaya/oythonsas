article = input("article : ")
prix = float(input("prix : "))
quantite = int(input("quantité : "))
pourcentage = float(input("pourcentage % : "))


total = quantite * prix 
remise = (total * pourcentage)/100
payer = total- remise



print (f" le total {total:.2f}dh, la remise {remise:.2f}dh , et le prix à payer {payer:.2f}dh")


