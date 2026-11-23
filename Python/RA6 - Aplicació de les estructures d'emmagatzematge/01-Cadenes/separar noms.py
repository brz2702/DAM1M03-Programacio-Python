"""
#codi meu
noms = ""
while not noms.isalpha() and noms.find(" ") == -1 and noms.find(";") == -1:
    noms = input("Insereix els noms separant-los amb un punt i coma (;):\n")
    if not noms.isalpha() and noms.find(" ") == -1 and noms.find(";") == -1:
        print("Has d'escriure els noms separant-los amb un punt i coma (;).")

print(noms.title().replace(";","\n"))

#J's codi
cadena = "Pedro Sebastian;Andres;Anabel;Maria"
inici = 0
final = 0
for i in range(cadena.count(";")):
    nom = ""
    if i == 0:
        inici = 0
        final = cadena.find(";")
    else:
        inici = final + 1
        final = cadena.find(";", inici)

    nom = cadena[inici:final]
    print(nom)

nom_extra = "Bego"
extra = False
cadena = "Andres;Anabel;Maria;Pedro Sebastian;"
inici = 0
final = 0
for i in range(cadena.count(";")):
    nom = ""
    if i == 0:
        inici = 0
        final = cadena.find(";")
    else:
        inici = final + 1
        final = cadena.find(";", inici)
    nom = cadena[inici:final]
    if nom_extra < nom and not extra:
        print(nom_extra)
        extra = True
    print(nom)
"""
nom_extra = "Xenia"
cadena = "Andres;Anabel;Maria;Pedro Sebastian;"
inici = 0
final = 0
l_inicial = len(cadena)
for i in range(cadena.count(";")):
    nom = ""
    if i == 0:
        inici = 0
        final = cadena.find(";")
    else:
        inici = final + 1
        final = cadena.find(";", inici)
    nom = cadena[inici:final]
    if nom_extra < nom:
        cadena = cadena[:inici] + nom + ";" + cadena[inici:]
        break
if len(cadena) == l_inicial:
    cadena += nom_extra + ";"
print(cadena)