"""
correu = usuari@domini
1) un sol @
2) longitud tant d'usuari com de domini ha de ser > 0
3) entre dos punts, len > 0 (no poden haver-hi dos punts seguits)
4) contingut exclusivament alfanumèric
"""
valid = False
while not valid:
    correu = input("Insereix el teu correu:\n")
    valid = True

    if correu.count("@") != 1:
        valid = False
    else:
        usuari = correu[:correu.find("@")] + "."
        domini = correu[correu.find("@") + 1:] + "."

        for i in range (usuari.count(".")):
            if i == 0:
                inici = 0
                final = usuari.find(".")
            else:
                inici = final + 1
                final = usuari.find(".", inici)
            fragment = usuari[inici:final]
            if len(fragment) == 0:
                valid = False
            elif not fragment.isalnum():
                valid = False

        for i in range (domini.count(".")):
            if i == 0:
                inici = 0
                final = domini.find(".")
            else:
                inici = final + 1
                final = domini.find(".", inici)
            fragment = usuari[inici:final]
            if len(fragment) == 0:
                valid = False
            elif not fragment.isalnum():
                valid = False

#no funciona (para variar ig)