import AWS_compression as amsc

# ruta_imagen = input("Ruta o nombre de la imagen a comprimir:\n")
# ruta_imagen_comprimida = input("Ruta o nombre de la imagen comprimida:\n")
ruta_imagen = "logo_esteve.jpeg"
ruta_imagen_comprimida = "aa_logo_comprimido.jpg"

comprimida_r = []
comprimida_g = []
comprimida_b = []
comprimida_columnas_r = []
comprimida_columnas_g = []
comprimida_columnas_b = []
# Leer imagen
matriz_r, matriz_g, matriz_b, ancho, alto = amsc.imagen_a_matrices(ruta_imagen)


######################################################################
##### ESCRIBE TU CÓDIGO DE COMPRESIÓN DE IMÁGENES A CONTINUACIÓN #####
######################################################################

for fila in range(len(matriz_r)):
    comprimida_columnas_r.append([])
    for columna in range(0, len(matriz_r), 2):
        if len(matriz_r) % 2 == 1 and columna == len(matriz_r[0]) - 1:
            comprimida_columnas_r[fila].append(matriz_r[fila][columna])
        else:
            comprimida_columnas_r[fila].append((matriz_r[fila][columna] + matriz_r[fila][columna + 1]) // 2)

for fila in range(len(matriz_g)):
    comprimida_columnas_g.append([])
    for columna in range(0, len(matriz_g), 2):
        if len(matriz_g) % 2 == 1 and columna == len(matriz_g[0]) - 1:
            comprimida_columnas_g[fila].append(matriz_g[fila][columna])
        else:
            comprimida_columnas_g[fila].append((matriz_g[fila][columna] + matriz_g[fila][columna + 1]) // 2)

for fila in range(len(matriz_b)):
    comprimida_columnas_b.append([])
    for columna in range(0, len(matriz_b), 2):
        if len(matriz_b) % 2 == 1 and columna == len(matriz_b[0]) - 1:
            comprimida_columnas_b[fila].append(matriz_b[fila][columna])
        else:
            comprimida_columnas_b[fila].append((matriz_b[fila][columna] + matriz_b[fila][columna + 1]) // 2)

for fila in range(0, len(comprimida_columnas_r), 2):
    comprimida_r.append([])
    for columna in range(0, len(comprimida_columnas_r[0])):
        if len(comprimida_r) % 2 == 1 and fila == len(comprimida_columnas_r) - 1:
            comprimida_r[fila // 2].append(comprimida_columnas_r[fila][columna] + comprimida_columnas_r[fila][columna])
        else:
            comprimida_r[fila // 2].append(
                (comprimida_columnas_r[fila][columna] + comprimida_columnas_r[fila + 1][columna]) // 2)

for fila in range(0, len(comprimida_columnas_g), 2):
    comprimida_g.append([])
    for columna in range(0, len(comprimida_columnas_g[0])):
        if len(comprimida_g) % 2 == 1 and fila == len(comprimida_columnas_g) - 1:
            comprimida_g[fila // 2].append(comprimida_columnas_g[fila][columna] + comprimida_columnas_g[fila][columna])
        else:
            comprimida_g[fila // 2].append(
                (comprimida_columnas_g[fila][columna] + comprimida_columnas_g[fila + 1][columna]) // 2)

for fila in range(0, len(comprimida_columnas_b), 2):
    comprimida_b.append([])
    for columna in range(0, len(comprimida_columnas_b[0])):
        if len(comprimida_b) % 2 == 1 and fila == len(comprimida_columnas_b) - 1:
            comprimida_b[fila // 2].append(comprimida_columnas_b[fila][columna] + comprimida_columnas_b[fila][columna])
        else:
            comprimida_b[fila // 2].append(
                (comprimida_columnas_b[fila][columna] + comprimida_columnas_b[fila + 1][columna]) // 2)

# Las matrices de la imagen original son matriz_r, matriz_g y matriz_b
# una para cada canal.
# Crea tres matrices nuevas llamadas: comprimida_r, comprimida_g y
# comprimida_b con el fin de comprimir las matrices de la imagen 
# original.
# Utiliza los diferentes métodos de compresión explicados por el 
# profesor en clase.

######################################################################
##### FINAL DE TU CÓDIGO DE COMPRESIÓN DE IMÁGENES ###################
######################################################################

# Mostrar estadísticas de compresión
amsc.mostrar_stats(matriz_r, matriz_g, matriz_b, comprimida_r, comprimida_g, comprimida_b)

# Guardar matriz comprimida
amsc.matrices_a_imagen(comprimida_r, comprimida_g, comprimida_b, ruta_imagen_comprimida)