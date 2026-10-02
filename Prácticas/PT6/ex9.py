"""
Escriu un programa que pregunti quants números vas a introduir, demani aquests números
i mostri per pantalla la quantitat de números negatius introduïts
"""
i = ""
while not i.isdigit():
    i = input("Quants números vas a introduir? ")
    if not i.isdigit():
        print("Has de respondre amb un nombre enter.")
i = int(i)
x = 0
while i > 0:
    n = input(f"Introdueix el número (falten {i}): ")
#Com el guió "-" i el punt "." a un str fan que str.isdigit() sigui True,
#aquest condicional accepta strings compostos pels caracters "-", "." i qualsevol xifra
    if not n.isdigit() and float(n) >= 0 and float(n) == float(n)//1:
        print("Només pots introduir números.")
        continue
    if float(n) < 0:
        x += 1
    i -= 1
print(f"Has escrit {x} números negatius.")