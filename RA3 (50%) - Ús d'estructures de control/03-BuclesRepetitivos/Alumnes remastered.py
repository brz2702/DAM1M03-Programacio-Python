#ahora para terminar el bucle habrá que responder a una pregunta
cabecera = " Alumnos ".center(60,"*") + "\n" + "{:15}{:10}{:>15}     {:10}".format("Dni", "Nombre", "Nota", "Nota Boletín") + "\n" + "*"*60
lista = ""
n = 1
salir = False

while not salir:
    dni = input(f"Datos Alumno nº{n}:\nDNI: ")
    nombre = input("Nombre: ")
    nota = float(input("Nota: "))

    if nota < 5:
        nota_boletín = "Suspendido"
    elif nota < 6:
        nota_boletín = "Aprobado"
    elif nota < 7:
        nota_boletín = "Bien"
    elif nota < 9:
        nota_boletín = "Notable"
    else:
        nota_boletín = "Excelente"

    lista += "\n{:15}{:10}{:15.3f}     {:10}".format(dni,nombre,nota,nota_boletín)
    print(cabecera + lista)
    respuesta = input("¿Repetir para un alumno más?(S/N)\n")
    if respuesta != "S":
        salir = True
    n = n + 1