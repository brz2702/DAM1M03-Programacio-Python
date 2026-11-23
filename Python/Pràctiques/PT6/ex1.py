"""
L’usuari triarà una opció, i si és adequada ( 1 , 2 o 3 ) farà el següent:
en el cas 1:
 demanarà dos números.
 mostrarà la suma per pantalla i s’esperarà a que es premi alguna tecla.
 quan s’hagi premut qualsevol tecla, tornarà al menú esborrant la pantalla.
en el cas 2:
 demanarà dos números.
 mostrarà la resta per pantalla i s’esperarà a que es premi alguna tecla.
 quan s’hagi premut qualsevol tecla, i tornarà al menú esborrant la pantalla.
en el cas 3:
 demanarà dos números.
 mostrarà el producte per pantalla i s’esperarà a que es premi alguna tecla.
 quan s’hagi premut qualsevol tecla, i tornarà al menú esborrant la pantalla.
en el cas 4:
 demanarà dos números. Si el segon número és 0, printarà un missatge d’error,
en cas contrari, mostrarà la divisió per pantalla i s’esperarà a que es premi
alguna tecla.
 quan s’hagi premut qualsevol tecla, i tornarà al menú esborrant la pantalla.
en el cas 0:
 el programa s’acaba
El programa no finalitzarà fins que l’usuari pressioni la tecla 0.
"""
cap = "CALCULADORA\nMenu Principal\n\n1 - Sumar\n2 - Restar\n3 - Multiplicar\n4 - Dividir\n0 - Sortir\n"
sortir = False
while not sortir:
    print(cap)
    opcio = input("Opció: ")
    if not(opcio.isdigit()) or int(opcio) < 0 or int(opcio) > 4:
        if not opcio.isdigit():
            print("Has d'escollir un número enter.")
            input("Prem enter per continuar...\n")
        elif int(opcio) < 1 or int(opcio) > 4:
            print("Has d'escollir un número enter entre 0 i 4.")
            input("Prem enter per continuar...\n")
    else:
        print("")
        opcio = int(opcio)
        if opcio == 1:
            n1 = ""
            n2 = ""
            print("Es calcularà n1 + n2:")
            while not n1.isdigit():
                n1 = input("n1: ")
                if not n1.isdigit():
                    print("Has d'escriure un número.")
                    input("Prem enter per continuar...\n")
            while not n2.isdigit():
                n2 = input("n2: ")
                if not n2.isdigit():
                    print("Has d'escriure un número.")
                    input("Prem enter per continuar...\n")
            print(f"{int(n1)} + {int(n2)} = {int(n1) + int(n2)}")
            input("Prem enter per continuar...\n")
        elif opcio == 2:
            n1 = ""
            n2 = ""
            print("Es calcularà n1 - n2:")
            while not n1.isdigit():
                n1 = input("n1: ")
                if not n1.isdigit():
                    print("Has d'escriure un número.")
                    input("Prem enter per continuar...\n")
            while not n2.isdigit():
                n2 = input("n2: ")
                if not(n2.isdigit()):
                    print("Has d'escriure un número.")
                    input("Prem enter per continuar...\n")
            print(f"{int(n1)} - {int(n2)} = {int(n1) - int(n2)}")
            input("Prem enter per continuar...\n")
        elif opcio == 3:
            n1 = ""
            n2 = ""
            print("Es calcularà n1 · n2:")
            while not n1.isdigit():
                n1 = input("n1: ")
                if not n1.isdigit():
                    print("Has d'escriure un número.")
                    input("Prem enter per continuar...\n")
            while not n2.isdigit():
                n2 = input("n2: ")
                if not n2.isdigit():
                    print("Has d'escriure un número.")
                    input("Prem enter per continuar...\n")
            print(f"{int(n1)} · {int(n2)} = {int(n1) * int(n2)}")
            input("Prem enter per continuar...\n")
        elif opcio == 4:
            n1 = ""
            n2 = ""
            print("Es calcularà n1 / n2:")
            while not n1.isdigit():
                n1 = input("n1: ")
                if not n1.isdigit():
                    print("Has d'escriure un número.")
                    input("Prem enter per continuar...\n")
            while not n2.isdigit() or n2 == "0":
                n2 = input("n2: ")
                if not n2.isdigit():
                    print("Has d'escriure un número.")
                    input("Prem enter per continuar...\n")
                elif n2 == "0":
                    print("No es pot dividir entre zero.")
                    input("Prem enter per continuar...\n")
            print(f"{int(n1)} / {int(n2)} = {int(n1) / int(n2)}")
            input("Prem enter per continuar...\n")
        elif opcio == 0:
            input("El programa acabarà la seva execució quan premis enter...")
            sortir = True