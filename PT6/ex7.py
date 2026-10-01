"""
Escriu un programa que demani l’amplada i l’alçada d’un rectangle i el dibuixi de la següent manera:
Amplada del rectangle:  5
Alçada del rectangle:  4
*****
*   *
*   *
*   *
*****
"""
b = ""
h = ""
while not b.isdigit():
    b = input("Amplada del rectangle?: ")
    if not b.isdigit():
        print("Has de respondre amb un nombre enter.")
b = int(b)
while not h.isdigit():
    h = input("Alçada del rectangle?: ")
    if not h.isdigit():
        print("Has de respondre amb un nombre enter.")
h = int(h)
i = h - 2
if not (b*h == 0):
    print("*"*b)
    while i > 0:
#Aquest condicional evita que s'imprimeixi un rectangle de base 2 quan b = 1
        if b > 1:
            print("*".ljust(b//2) + "*".rjust(b//2))
        else:
            print("*")
        i -= 1
# Aquest condicional evita que s'imprimeixi un rectangle d'alçada 2 quan h = 1
    if h > 1:
        print("*"*b)