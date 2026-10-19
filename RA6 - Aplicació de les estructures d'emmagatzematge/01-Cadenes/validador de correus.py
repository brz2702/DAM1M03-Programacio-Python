"""
correu = usuari@domini
1) un sol @
2) longitud tant d'usuari com de domini ha de ser > 0
3) entre dos punts, len > 0 (no poden haver dos punts seguits)
4) contingut exclusivament alfanumèric
"""
valid = False
while not valid:
    correu = input("Insereix el teu correu:\n")
    if correu.count("@") == 1 and len(correu[correu.find("@"):]) >= 1 and len(correu[:correu.find("@")]) >= 1 and correu[:correu.find("@")].count(".") == 1 and len(correu[correu.find("@"):]) >= 1:
        print(f"El correu {correu} és vàlid!")
        valid = True
    else:
        print("Correu non vàlid, torna a intentar-ho.\n")

#todavía a medio hacer