"""
1.
Programa que genera un número aleatori de l’1 al 10. L’usuari ha d’encertar el número i el programa no
finalitzarà fins que l’usuari encerti el número. Cada vegada que l’usuari falla, el programa mostrarà un
missatge d’error.

import random
nrandom = random.randint(1, 10)
encert = False
while not encert:
    resposta = input("Intenta endevinar el nombre enter aleatori entre l'1 i el 10: ")
    if not resposta.isdigit():
        print("Has d'intentar un nombre enter entre l'1 i el 10.")
    elif int(resposta) == nrandom:
        print("Has encertat!")
        encert = True

2.
Programa que permet a l’usuari que endevini un número aleatori entre l’1 al 100. L’usuari disposarà de 5
intents per endevinar el número. A cada intent de l’usuari se l’indicarà si el número generat aleatòriament
és menor o major que el que ha dit l’usuari.

import random
nrandom = random.randint(1, 100)
print(nrandom)
i = 5
while i > 0:
    resposta = input(f"Tens {i} intents per endevinar el nombre enter aleatori entre l'1 i el 100: ")
    if not resposta.isdigit():
        print(f"Has d'intentar un nombre enter entre l'1 i el 100.")
    elif int(resposta) == nrandom:
        print("Has encertat!")
        break
    else:
        i -= 1
        if int(resposta) < nrandom:
            print("El nombre aleatori és més gran.")
        else:
            print("El nombre aleatori és més petit.")

3.
Crear un programa que permeti jugar al joc pedra, paper i tisora. L’ordinador generarà un número aleatori
de l’1 al 3 (1:pedra, 2: paper i 3:tisora) i l’usuari introdueix un número de l’1 al tres per tal de guanya la
partida. L’objectiu és guanyar a l’ordinador seleccionant l’arma que guanya segons aquestes regles:
 La pedra aixafa la tisora. (Guanya la pedra.)
 La tisora talla el paper. (Guanya la tisora.)
 El paper envolta a pedra. (Guanya el paper.)
 En cas d’empat (que dos jugadors escullin el mateix element, es torna a jugar.

import random
empat = True
while empat:
    ordinador = random.randint(1, 3)
    jugador = input("Escull una xifra (1: pedra, 2: paper, 3: tisora): ")
    if not jugador.isdigit() or int(jugador) < 1 or int(jugador) > 3:
        print(f"Has d'escollir una xifra enter entre l'1 i el 3.")
    elif ordinador == int(jugador):
        print("Heu empatat.")
    elif ordinador == 1 and int(jugador) == 2 or ordinador == 2 and int(jugador) == 3 or ordinador == 3 and int(jugador) == 1:
        empat = False
        print("Has guanyat!")
    else:
        empat = False
        print("Has perdut!")

4.
Crea un programa que escull dos números enters aleatoris A i B però no els mostri per pantalla. Si els
dos números fossin iguals, tornarà a repetir-se la elecció fins que siguin diferents. El programa
preguntarà per quin dels dos números apostem, A o B (guanya el número més alt).
Una vegada l’usuari hagi introduït la seva aposta, el programa mostrarà el valor de A i B, dirà si hem
guanyat l’aposta (encertat el número més alt) o perdut i ens dirà quantes partides hem guanyat i
perdut fins al moment. Després d’una jugada, ens preguntarà si volem tornar a jugar altre cop.
 Exemple d’execució:
 Apostes per A o per B ? : A
A treu un 9 i B treu un 6 HAS GUANYAT!!!
Portes1 partida guanyada i 0 partida perduda
Vols provar un altre cop ? (S/N) : S
Apostes per A o per B ? : A
A treu un 1 i B treu un 8 HAS PERDUT!!!
Portes 1 partida guanyada i 1 partida perduda
Vols provar un altre cop ? (S/N) : N
Adéu
"""
import random
ludopatia = True
victories = 0
derrotes = 0
while ludopatia:
    empat = True
    while empat:
        a = random.randint(0,100)
        b = random.randint(0,100)
        if a != b:
            if a < b:
                guanyador = "B"
            else:
                guanyador = "A"
            empat = False
    aposta = input("Apostes per A o per B?\n")
    if aposta != "A" and aposta != "B":
        print("Escull entre A i B.")
    else:
        print(f"A = {a}\nB = {b}")
        if aposta != guanyador:
            print("Has perdut!")
            derrotes += 1
        else:
            print("Has guanyat!")
            victories += 1
        print(f"Victories: {victories}\nDerrotes: {derrotes}")
        continuar = input("Continuar? (S/N)\n")
        if continuar != "S":
            ludopatia = False
            if victories > derrotes:
                print("Et retires guanyant!")
            else:
                print("Més sort la próxima vegada!")