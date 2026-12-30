n = int(input("depart : "))
etapes = 0
max = n
while n > 1:
    etapes  += 1
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    if n > max:
        max = n
print(f"{etapes}etapes , {max} le maximum")