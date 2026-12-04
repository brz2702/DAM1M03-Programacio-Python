import random
#ex1 (lo hice)
print("ex1")
lista = []
for i in range(100):
    lista.append(random.randrange(100))
print(lista)

for pasada in range(len(lista) - 1):
    for i in range(len(lista) - (pasada + 1)):
        if lista[i] > lista[i + 1]:
            aux = lista[i]
            lista[i] = lista[i + 1]
            lista[i + 1] = aux
print(lista)

#ex2 (soy un fraude y no supe hacerlo cfff)
print("\nex2")
for pasada in range(len(lista) - 1):
    for i in range(len(lista) - 1, pasada, - 1):
        if lista[i] > lista[i - 1]:
            aux = lista[i]
            lista[i] = lista[i - 1]
            lista[i - 1] = aux
print(lista)

#ex3 (lo hice)
print("\nex3")
dimension = 4
matriz = []
datos = ""
for fila in range(dimension):
    matriz.append([])
    for columna in range(dimension):
        matriz[fila].append(random.randrange(100))
        datos += str(matriz[fila][columna]).rjust(5)
    datos += "\n"
print(datos)

#ex4 (lo hice)
print("\nex4")
for columna in range(dimension):
    for pasada in range(dimension - 1):
        for i in range(dimension - (pasada + 1)):
            if matriz[i][columna] > matriz[i + 1][columna]:
                aux = matriz[i][columna]
                matriz[i][columna] = matriz[i + 1][columna]
                matriz[i + 1][columna] = aux

datos = ""
for fila in range(dimension):
    for columna in range(dimension):
        datos += str(matriz[fila][columna]).rjust(5)
    datos += "\n"
print(datos)

#ex5 (literalmente lo mismo que el anterior, suspenso de absoluto fraude yet again)
print("\nex5")
for columna in range(dimension):
    for pasada in range(dimension - 1):
        for i in range(dimension -1, pasada, - 1):
            if matriz[i][columna] < matriz[i - 1][columna]:
                aux = matriz[i][columna]
                matriz[i][columna] = matriz[i - 1][columna]
                matriz[i - 1][columna] = aux

datos = ""
for fila in range(dimension):
    for columna in range(dimension):
        datos += str(matriz[fila][columna]).rjust(5)
    datos += "\n"
print(datos)

#suspendido de absoluto pecho frío, era cambiar (dimension - (pasada + 1)) por (dimension - 1, pasada, - 1), todos los [i + 1] por [i - 1] y el > por un <.
#por no repasar me toca tanquearme horas de refuerzo y, por ende, ir a inglés.

#ex6 (ni lo intenté por falta de tiempo (lo perdí por gilipollas ig))
#nótese que la matriz de la que sale el resultado es de la resultante del ejercicio 4 y 5 a no ser que estos estén comentados a la vez
print("\nex6")

nueva_matriz = []
for nueva_fila in range(dimension):
    nueva_matriz.append([])
    for nueva_columna in range(dimension):
        nueva_matriz[nueva_fila].append(0)
        for columna in range(dimension):
            if matriz[nueva_fila][columna] % 2 == 0 and nueva_columna != columna:
                nueva_matriz[nueva_fila][nueva_columna] += 1

datos = ""
for fila in range(dimension):
    for columna in range(dimension):
        datos += str(nueva_matriz[fila][columna]).rjust(5)
    datos += "\n"
print(datos)