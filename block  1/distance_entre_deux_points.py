import math
# ex2 _2
x1 = float(input("entree x1 : "))
y1 = float(input("entree y1 : "))
x2 = float(input("entree x2 : "))
y2 = float(input("entree y2 : "))

dis = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
print(f"Distance : {dis:.2f}")