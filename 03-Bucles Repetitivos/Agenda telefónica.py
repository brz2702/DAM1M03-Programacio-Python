"""
Vamos a crear un programa que nos sirva como agenda telefónica.
El programa empezará con un menú muy simple:
#
1)Nuevo Telefono
2)Mostrar agenda
3)Salir
Opcion:
#
Si clicamos una opción diferente, el programa nos avisará mostrando
un mensaje que nos avise que la opción es incorrecta,
y seguidamente volverá a mostrar el menú
#
#
Si entramos en la opcion 1, nos pedirá un nombre y un teléfono, nos
mostrará un mensaje de confirmación para guardar el nuevo contacto,
y en caso que confirmemos, se añadirá el contacto a nuestra agenda,
y seguidamente volverá a mostrar el menú
#
Si entramos en la opción 2, nos mostrará la agenda en una tabla formateada correctamente
**Agenda**
Nombre                     Tfn
**
Nuria                777777777
Andres               909090909
#
Nos mostrará un mensaje del tipo "Enter to continue" que pausará el programa, y cuando
presionemos intro volverá a mostrarnos el menú
#
Si vamos a la opción 3, nos mostrará un mensaje del tipo:
"Saliendo del programa", se quedará pausado con un mensaje del tipo
"Enter to continue" y al presionar intro se terminará la ejecución del programa
"""

menu = "Agenda Telefònica\n1)Nuevo Telefono\n2)Mostrar agenda\n3)Salir\n"
salir = False
opcion = ""
cabecera = " Agenda ".center(20,"*") + "\nNombre".ljust(10) + "Tfn\n".rjust(10) + "*"*20 + "\n"
lista = ""
while not salir:
    print(menu)
    opcion = input("Opción:\n")
    if not opcion.isdigit():
        print("La opción debe ser un número.")
        input("Presiona enter para continuar.")
    elif int(opcion) < 1 or int(opcion) > 3:
        print("El valor de la opción debe ser 1, 2 o 3.")
        input("Presiona enter para continuar.")
    else:
        opcion = int(opcion)
        if opcion == 1:
            nombre = input("Ingrese un nombre: ")
            tfn = ""
            while not tfn.isdigit():
                tfn = input("Ingrese un teléfono: ")
                if not tfn.isdigit():
                    print("El teléfono debe ser un número.")
                    input("Presiona enter para continuar.")
            guardar = input("¿Guardar un nuevo contacto? (S/N)\n")
            if guardar == "S":
                print("Se ha guardado el contacto.")
                lista += "{:10}{:>10}".format(nombre, tfn)
            else:
                print("No se ha guardado el contacto.")
            input("Pulse enter para vovler al menú.")
        elif opcion == 2:
            print(cabecera + lista)
            input("\nPulse enter para vovler al menú.")
        elif opcion == 3:
            input("Pulse enter para salir.")
            salir = True