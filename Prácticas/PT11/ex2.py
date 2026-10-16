"""
Crear un programa per validació de contrasenyes. Aquest programa, haurà de complir
amb els següents criteris d'acceptació:
o La contrasenya ha de tenir un mínim de 8 caràcters.
o Una contrasenya ha de contenir lletres minúscules, majúscules, números i
almenys 1 caràcter no alfanumèric.
o La contrasenya no pot contenir espais en blanc.
o Contrasenya vàlida, retorna True.
o Contrasenya no vàlida, retorna el missatge "La contrasenya triada no és segura".
"""
valid = False
while not valid:
    print("Insereix una contrasenya")
    password = input("(Ha de tenir un mínim de 8 caràcters que incloguin lletres minúscules, majúscules, números i un o més caràcters no alfanumèrics)\n")
    if len(password) > 8 and password != password.lower() and password != password.upper() and not password.isalnum() and password.find(" ") == -1:
        valid = True
    else:
        print("La contrasenya triada no és segura.")
print(f"La contrasenya ({password}) és valida.")