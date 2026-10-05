Menu0 = "Menu0".center(25, "*") + "\n1)Menu01\n2)Menu02\n3)Exit"
Menu01 = "\n" + "Menu01".center(25, "*") + "\n1)Menu011\n2)Menu012\n3)Back"
Menu02 = "\n" + "Menu02".center(25, "*") + "\n1)Menu021\n2)Menu022\n3)Back"
Menu011 = "\n" + "Menu011".center(25, "*") + "\n1)Menu0111\n2)Menu0112\n3)Back"
Menu012 = "\n" + "Menu012".center(25, "*") + "\n1)Menu0121\n2)Menu0122\n3)Back"
Menu021 = "\n" + "Menu021".center(25, "*") + "\n1)Menu0211\n2)Menu0212\n3)Back"
Menu022 = "\n" + "Menu022".center(25, "*") + "\n1)Menu0221\n2)Menu0222\n3)Back"
salir0 = False
salir01 = False
salir02 = False
salir011 = False
salir012 = False
salir021 = False
salir022 = False
while not salir0:
    print(Menu0)
    opcion = input("->Opción: ")
    if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        print("Opción no válida".center(25, "=") + "\n")
    else:
        opcion = int(opcion)
        #Menu01
        if opcion == 1:
            while not salir01:
                print(Menu01)
                opcion = input("->Opción: ")
                if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
                    print("Opción no válida".center(25, "=") + "\n")
                else:
                    opcion = int(opcion)
                    #Menu011
                    if opcion == 1:
                        while not salir011:
                            print(Menu011)
                            opcion = input("->Opción: ")
                            if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
                                print("Opción no válida".center(25, "=") + "\n")
                            else:
                                opcion = int(opcion)
                                # Menu0111
                                if opcion == 1:
                                    print("Has elegido el Menu0111\n")
                                # Menu0112
                                elif opcion == 2:
                                    print("Has elegido el Menu0112\n")
                                # Back
                                elif opcion == 3:
                                    salir011 = True
                    #Menu012
                    elif opcion == 2:
                        while not salir012:
                            print(Menu012)
                            opcion = input("->Opción: ")
                            if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
                                print("Opción no válida".center(25, "=") + "\n")
                            else:
                                opcion = int(opcion)
                                # Menu0121
                                if opcion == 1:
                                    print("Has elegido el Menu0121\n")
                                # Menu0122
                                elif opcion == 2:
                                    print("Has elegido el Menu0122\n")
                                # Back
                                elif opcion == 3:
                                    salir012 = True
                    #Back
                    elif opcion == 3:
                        salir01 = True
        #Menu02
        elif opcion == 2:
            while not salir02:
                print(Menu02)
                opcion = input("->Opción: ")
                if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
                    print("Opción no válida".center(25, "=") + "\n")
                else:
                    opcion = int(opcion)
                    #Menu021
                    if opcion == 1:
                        while not salir021:
                            print(Menu021)
                            opcion = input("->Opción: ")
                            if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
                                print("Opción no válida".center(25, "=") + "\n")
                            else:
                                opcion = int(opcion)
                                # Menu0211
                                if opcion == 1:
                                    print("Has elegido el Menu0211\n")
                                # Menu0212
                                elif opcion == 2:
                                    print("Has elegido el Menu0212\n")
                                # Back
                                elif opcion == 3:
                                    salir021 = True
                    #Menu022
                    elif opcion == 2:
                        while not salir022:
                            print(Menu022)
                            opcion = input("->Opción: ")
                            if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
                                print("Opción no válida".center(25, "=") + "\n")
                            else:
                                opcion = int(opcion)
                                # Menu0221
                                if opcion == 1:
                                    print("Has elegido el Menu0221\n")
                                # Menu0222
                                elif opcion == 2:
                                    print("Has elegido el Menu0222\n")
                                # Back
                                elif opcion == 3:
                                    salir022 = True
                    #Back
                    elif opcion == 3:
                        print("")
                        salir02 = True
        #Exit
        elif opcion == 3:
            salir0 = True