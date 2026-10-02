"""
Programa que li demani a l’usuari quants números va a introduir, a continuació demani
cadascun d’aquests números i mostri per pantalla quin és el menor, quin el major i la mitjana
de tots els números introduïts
"""
i = ""
while not i.isdigit():
    i = input("Quants números vas a introduir? ")
    if not i.isdigit():
        print("Has de respondre amb un nombre enter.")
i = int(i)
imax = i
total = 0
while i > 0:
    n = input(f"Introdueix el número (falten {i}): ")
    if not n.isdigit():
        print("Només pots introduir números.")
        continue
    n = int(n)
    total += n
    if i == imax:
        max = n
        min = n
    else:
        if n < min:
            min = n
        if n > max:
            max = n
    i -= 1

print(f"El major dels nombres inserit és {max}, el menor és {min} i la mitjana de tots és {total/imax}")