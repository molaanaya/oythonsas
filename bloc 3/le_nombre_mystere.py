











secret = 37
s= 0 
n = None
while n !=secret:
    s+=1
    n = int (input("entree "))
    if n<secret :
        print(" petit ")
    else:
        print("grand  ")
print (f"bravo tu es {s} essais ")

