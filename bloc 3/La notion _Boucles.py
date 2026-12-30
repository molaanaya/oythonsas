total = 0
for n in range(1, 4):
    total = total + n
    print("tour", n, "total", total)
#tour 1 total 1
#tour 2 total 3
#tour 3 total 6 

######
m = 1
while m <= 3:
    m = m + 1    ## if suprimer  ceci line il obtiondra un ereur syntax
print("m a la sortie :", m)

####
for i in range(1, 11):
    if i == 4:
        continue
    if i == 8:
        break
    print(i)

###
while True:
    D = input("tape un mot  : ")
    if D == "stop":
        break
print("Fin")