
"""
Crear un programa per a la validació de noms d'usuaris. Aquest programa, haurà de
complir amb els següents criteris d'acceptació:
o El nom d'usuari ha de contenir un mínim de 6 i un màxim de 12.
o El nom d’usuari ha de ser alfanumèric.
o Nom d'usuari amb menys de 6 caràcters, retorna el missatge "El nom de usuari ha
de contenir almenys 6 caràcters "
o Nom d'usuari amb més de 12 caràcters, retorna el missatge "El nom de usuari no
pot contenir més de 12 caràcters "
o Nom d'usuari amb caràcters diferents als alfanumèrics, retorna el missatge "El
nom d'usuari pot contenir només lletres i números"
o Nom d'usuari vàlid, retorna True.
"""
valid = False
while not valid:
    print("Insereix un nom d'usuari")
    username = input("(Ha de contenir entre 6 i 12 caràcters alfanumèrics)\n")
    if len(username) < 6:
        print("El nom de usuari ha de contenir almenys 6 caràcters")
    elif len(username) > 12:
        print("El nom de usuari no pot contenir més de 12 caràcters")
    elif not username.isalnum():
        print("El nom s'usuari pot contenir només lletres i números.")
    else:
        valid = True
print(f"El nom d'usuari escollit ({username}) és valid.")