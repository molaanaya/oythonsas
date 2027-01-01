def calcul_total(prix, remise, frais):
    return float(prix - prix * remise / 100 + frais)

print(calcul_total(100, 0, 5))  
print(calcul_total(100, 10, 5))  
print(calcul_total(200, 0, 0))   