h = int(input("hauteur : "))

for i in range(1, h + 1):
    esp = " " * (h - i)
    etw = "*" * (2 * i - 1)
    print(esp + etw)