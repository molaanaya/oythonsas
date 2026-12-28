reste = int(input("Monnaie à rendre : "))

print(f"Billets de 50 : {reste // 50}")
reste = reste % 50
print(f"Billets de 20 : {reste // 20}")
reste = reste % 20
print(f"Pièces de 10 : {reste // 10}")
reste = reste % 10
print(f"Pièces de 5 : {reste // 5}")
reste = reste % 5
print(f"Pièces de 2 : {reste // 2}")
reste = reste % 2
print(f"Pièces de 1 : {reste}")