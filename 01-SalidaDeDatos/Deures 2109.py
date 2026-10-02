cabecera = "{:10}{:19}{:>6}\n".format("DNI", "Nombre", "Nota") + "Alumnos".center(35, "*")
lista = cabecera
i = int(input("Cantidad de alumnos: "))

while i>0:
    dni = input("DNI: ")
    nombre = input("Nombre: ")
    nota = float(input("Nota: "))
    lista += "\n{:10}{:19}{:>6.4f}\n".format(dni, nombre, nota)
    print(lista)
    i -= 1
