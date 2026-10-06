#Cambios de esta versión: las ariables booleanas ahora marcan la entrada a cada menú en lugar de su salida
from pickle import TRUE

Menu0 = "Menu0".center(25, "*") + "\n1)Menu01\n2)Menu02\n3)Exit"
Menu01 = "\n" + "Menu01".center(25, "*") + "\n1)Menu011\n2)Menu012\n3)Back"
Menu02 = "\n" + "Menu02".center(25, "*") + "\n1)Menu021\n2)Menu022\n3)Back"
Menu011 = "\n" + "Menu011".center(25, "*") + "\n1)Menu0111\n2)Menu0112\n3)Back"
Menu012 = "\n" + "Menu012".center(25, "*") + "\n1)Menu0121\n2)Menu0122\n3)Back"
Menu021 = "\n" + "Menu021".center(25, "*") + "\n1)Menu0211\n2)Menu0212\n3)Back"
Menu022 = "\n" + "Menu022".center(25, "*") + "\n1)Menu0221\n2)Menu0222\n3)Back"
flg0 = True
flg01 = False
flg02 = False
flg011 = False
flg012 = False
flg021 = False
flg022 = False
salir = False
while not salir:
    #Menu0
    while flg0:
        print(Menu0)
        opcion = input("->Opción: ")
        if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
            print("Opción no válida".center(25, "=") + "\n")
        else:
            opcion = int(opcion)
            if opcion == 1:
                flg01 = True
            elif opcion == 2:
                flg02 = True
            elif opcion == 3:
                salir = True
            flg0 = False

    #Menu01
    while flg01:
        print(Menu01)
        opcion = input("->Opción: ")
        if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
            print("Opción no válida".center(25, "=") + "\n")
        else:
            opcion = int(opcion)
            if opcion == 1:
                flg011 = True
            elif opcion == 2:
                flg012 = True
            elif opcion == 3:
                flg0 = True
            flg01 = False

    # Menu02
    while flg02:
        print(Menu02)
        opcion = input("->Opción: ")
        if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
            print("Opción no válida".center(25, "=") + "\n")
        else:
            opcion = int(opcion)
            if opcion == 1:
                flg021 = True
            elif opcion == 2:
                flg022 = True
            elif opcion == 3:
                flg0 = True
            flg02 = False

    # (te puedes imaginar el resto, es copiar y pegar esa estructura de whiles)