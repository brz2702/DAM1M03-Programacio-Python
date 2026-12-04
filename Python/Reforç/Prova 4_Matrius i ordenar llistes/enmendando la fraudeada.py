import random

#Exercici 1 (1 punt)
#Crea una llista de 100 nombres aleatoris i després ordena la llista
#fent servir el mètode de la bombolla.

llista_ex1 = []
for i in range(100):
    llista_ex1.append(random.randrange(100))

print("Llista Original:", llista_ex1, sep = "\n")

for passada in range(len(llista_ex1)):
    for i in range(len(llista_ex1) - (passada + 1)):
        if llista_ex1[i] > llista_ex1[i + 1]:
            aux = llista_ex1[i]
            llista_ex1[i] = llista_ex1[i + 1]
            llista_ex1[i + 1] = aux

print("\nLlista Ordenada:", llista_ex1, sep = "\n")

#Exercici 2 (1 punt)
#Crea una llista de 100 nombres aleatoris i després ordena la llista
#fent servir el mètode de la bombolla
#però fent el recorregut al revés, del darrer element de la fila al
#primer.

llista_ex2 = []
for i in range(100):
    llista_ex2.append(random.randrange(100))

print("\nLlista Original:", llista_ex2, sep = "\n")

for passada in range(len(llista_ex2)):
    for i in range(len(llista_ex2) - 1, passada, -1):
        if llista_ex2[i] < llista_ex2[i - 1]:
            aux = llista_ex2[i]
            llista_ex2[i] = llista_ex2[i - 1]
            llista_ex2[i - 1] = aux

print("\nLlista Ordenada (Procés Invers):", llista_ex2, sep = "\n")

#Exercici 3 (1 punt)
#donada una dimensió X. Crea una matriu de X files i X columnes.
#Imprimeix-la donant-li un format com el següent:

matriu_ex3 = []
dades = ""
dimensio = 3

for fila in range(dimensio):
    matriu_ex3.append([])
    for columna in range(dimensio):
        matriu_ex3[fila].append(random.randrange(100))
        dades += str(matriu_ex3[fila][columna]).rjust(5)
    dades += "\n"

print("\nMatriu Original:", dades, sep = "\n")

#Exercici 4 (2 punts)
#Ordena les columnes de la matriu anterior fent servir el mètode de
#la bombolla.

for columna in range(dimensio):
    for passada in range(dimensio - 1):
        for i in range(dimensio - (passada + 1)):
            if matriu_ex3[i][columna] > matriu_ex3[i + 1][columna]:
                aux = matriu_ex3[i][columna]
                matriu_ex3[i][columna] = matriu_ex3[i + 1][columna]
                matriu_ex3[i + 1][columna] = aux

dades = ""
for fila in range(dimensio):
    for columna in range(dimensio):
        dades += str(matriu_ex3[fila][columna]).rjust(5)
    dades += "\n"

print("\nMatriu Amb Columnes Ordenades:", dades, sep = "\n")

#Exercici 5 (2,5 punts)
#Ordena les columnes de la matriu anterior fent servir el mètode de
#la bombolla fent el recorregut invers, de baix a dalt.

for columna in range(dimensio):
    for passada in range(dimensio - 1):
        for i in range(dimensio - 1, passada, - 1):
            if matriu_ex3[i][columna] < matriu_ex3[i - 1][columna]:
                aux = matriu_ex3[i][columna]
                matriu_ex3[i][columna] = matriu_ex3[i - 1][columna]
                matriu_ex3[i - 1][columna] = aux

dades = ""
for fila in range(dimensio):
    for columna in range(dimensio):
        dades += str(matriu_ex3[fila][columna]).rjust(5)
    dades += "\n"

print("\nMatriu Amb Columnes Ordenades (Procés Invers):", dades, sep = "\n")

#Exercici 6 (2,5 punts)
#A partir de la matriu anterior, crear una nova matriu on cada
#element serà la quantitat de nombres parells que hi ha a la mateixa
#fila, sense contar l'element que està a la mateixa posició.

matriu_ex6 = []

for fila in range(dimensio):
    matriu_ex6.append([])
    for columna in range(dimensio):
        matriu_ex6[fila].append(random.randrange(100))

for fila in range(dimensio):
    for columna in range(dimensio):
        valor = 0
        for element in matriu_ex3[fila]:
            if element % 2 == 0 and element != matriu_ex3[fila][columna]:
                valor += 1
        matriu_ex6[fila][columna] = valor

dades = ""
for fila in range(dimensio):
    for columna in range(dimensio):
        dades += str(matriu_ex6[fila][columna]).rjust(5)
    dades += "\n"

print("\nMatriu Ex6 (Partint De La Matriu Ordenada):", dades, sep = "\n")