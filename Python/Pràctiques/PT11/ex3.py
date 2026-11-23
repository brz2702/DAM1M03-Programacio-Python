"""
Crear un mòdul que sol·liciti a l'usuari l'ingrés d'un nom d'usuari i contrasenya i que els
validi utilitzant els mòduls generats en els dos exercicis anteriors.
"""
valid = False
while not valid:
    print("Primerament, insereix un nom d'usuari")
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

valid = False
while not valid:
    print("Ara, insereix una contrasenya")
    password = input("(Ha de tenir un mínim de 8 caràcters que incloguin lletres minúscules, majúscules, números i un o més caràcters no alfanumèrics)\n")
    if len(password) > 8 and password != password.lower() and password != password.upper() and not password.isalnum() and password.find(" ") == -1:
        valid = True
    else:
        print("La contrasenya triada no és segura.")
print(f"La contrasenya ({password}) és valida.")