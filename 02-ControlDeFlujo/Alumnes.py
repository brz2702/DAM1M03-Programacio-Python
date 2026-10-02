cabecera = "Alumnos".center(60,"*") + "\n" + "{:15}{:10}{:>15}     {:10}".format("Dni", "Nombre", "Nota", "Nota Boletín") + "\n" + "*"*60
i = 1
lista = ""

while i != 3:
    dni = input(f"Datos Alumno nº{i}:\nDNI: ")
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
    i += 1

print(cabecera + lista)