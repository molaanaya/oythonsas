note = float(input("your note  : "))
if note < 0 or note > 20:
    print("note invalide")
elif note >= 16:
    print("tres bien")
elif note >= 14:
    print("bien")
elif note >= 12:
    print("assez bien")
elif note >= 10:
    print("passable")
else:
    print("non admis")