"""
5.- L’Anna i en Bernat juguen a daus. Cada un d’ells comença amb nou punts (nou
fitxes). L’Anna escull senars i en Bernat parells. Tiren el dau. Si surt un
1, un 3 o un 5, l’Anna agafa 1, 3 o 5 punts d’en Bernat. Si surt un 2, un 4
o un 6, és en Bernat qui agafa 2, 4 o 6 fitxes a l’Anna. La partida s’acaba
quan un d’ells es queda sense punts.
Genera un programa que simuli el joc entre Anna i Bernat i ens digui qui
guanya. Poden jugar tantes vegades com vulguin, el programa finalitzarà quan
diguin que ja no volen jugar més
(por lo que sea, el nomre Bernat será escrito como Kp i Anna perderá una n)
"""
import random
sortir = False
Ana = 9
Kp = 9
print("L'Ana ha escollit senars i en Kp ha escollit parells.\nTots dos comencen amb 9 punts.")
input("Prem enter per resoldre el primer torn.")
while not sortir:
    dau = random.randint(1,6)
    print(f"Resultat del dau: {dau}")
    if dau%2 == 0:
        Kp += dau
        Ana -= dau
        print(f"El resultat és parell.\nEn Kp agafa {dau} punts de l'Ana!")
    else:
        Kp -= dau
        Ana += dau
        print(f"El resultat és senar.\nL'Ana agafa {dau} punts d'en Kp!")
    print(f"Puntuacions:\nKp: {Kp}\nAna: {Ana}")
    if Ana > 0 and Kp > 0:
        resposta = input("Prem enter per resoldre o SORTIR per acabar la partida.\n")
        if resposta == "SORTIR":
            sortir = True
    else:
        sortir = True