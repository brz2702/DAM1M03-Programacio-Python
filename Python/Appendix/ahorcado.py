import random

palabras = [
    # Animales
    "elefante", "jirafa", "delfin", "tortuga", "gallina", "murcielago",
    "cocodrilo", "mariposa", "caballo", "conejo", "ballena", "pinguino",
    "serpiente", "gorila", "leopardo", "cangrejo", "avestruz", "libelula",

    # Comida
    "naranja", "platano", "tortilla", "paella", "chocolate", "zanahoria",
    "ensalada", "hamburguesa", "macarrones", "sandia", "aguacate", "galleta",
    "mermelada", "calabacin", "croqueta", "melocoton",

    # Objetos de casa
    "ventana", "armario", "cortina", "lavadora", "frigorifico", "almohada",
    "espejo", "escalera", "paraguas", "bombilla", "cuchillo", "sartén",
    "alfombra", "estanteria", "microondas",

    # Naturaleza
    "montana", "volcan", "cascada", "bosque", "desierto", "tormenta",
    "arcoiris", "relampago", "glaciar", "pradera", "huracan", "isla",
    "oceano", "barranco", "amanecer",

    # Lugares y transporte
    "aeropuerto", "biblioteca", "hospital", "estacion", "supermercado",
    "autobus", "bicicleta", "submarino", "helicoptero", "motocicleta",
    "cementerio", "castillo", "playa", "museo", "plaza",

    # Informática
    "ordenador", "teclado", "pantalla", "programa", "variable", "funcion",
    "internet", "servidor", "algoritmo", "pixel", "archivo", "carpeta",
    "contrasena", "navegador", "bucle",

    # Profesiones
    "bombero", "profesor", "cocinero", "arquitecto", "enfermera", "piloto",
    "fotografo", "carpintero", "astronauta", "detective", "pintor", "cantante",

    # Otros
    "aventura", "misterio", "tesoro", "fantasma", "dragon", "pirata",
    "laberinto", "esqueleto", "brujula", "linterna",

    # Por joder (cortesía de brz2702)
    "baldio", "osmosis", "neurofibromatosis", "yemen", "endoscopia", "azabache",
    "marfileño", "tintilante", "tungsteno", "zarandaja", "carboxilico", "aguinaldo",
    "laceracion", "perfido", "boñiga", "cañamo", "uretra", "circuncision", "sodomia",
    "castidad", "plexo", "homeostasis", "inmiscible", "cleptomania", "blasfemia",
    "triquiñuela", "contusion", "urticaria", "hemorragia", "bohemio", "maniqueista"
    "alcornoque"
]
while True:
    palabra = random.choice(palabras)
    letras_acertadas = []
    letras_falladas = []
    vidas = 8

    print ("¡Vamos a jugar al ahorcado!")

    while vidas > 0:
        progreso = ""
        for letra in palabra:
            if letra in letras_acertadas:
                progreso += letra + " "
            else:
                progreso += "_ "
        print("\n" + progreso)
        print ("Vidas:", vidas, "| Letras falladas:", letras_falladas)

        if "_ " not in progreso:
            print ("¡Enhorabuena! La palabra era", palabra)
            break

        intento = input("Dime una letra: ").lower()

        if len(intento) != 1 or not intento.isalpha():
            print("Escribe solo una letra.")
        elif intento in letras_acertadas or intento in letras_falladas:
            print("Ya has probado esa letra.")
        elif intento in palabra:
            letras_acertadas.append(intento)
            print("¡Bien! Esa letra está en la palabra.")
        else:
            letras_falladas.append(intento)
            vidas -= 1
            print("Esa letra no está.")
    else:
        print ("\nTe has  quedado sin vidas. La palabra era:", palabra)

    for i in range(len(palabras)):
        if palabras[i] == palabra:
            print(f'Se ha eliminado "{palabra}" de la pool.')
            palabras.pop(i)
            break

    if input("Escribe lo que sea para salir.\nO no escribas nada y presiona enter para continuar.") != "":
        break