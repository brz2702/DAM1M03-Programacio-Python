agenda = [
    ["Alberto Castaño Sanchez", "Balmes 27 1º2º ", ["666344551","777000000"]],
    ["Enrique Casado Ruiz" , "Rocafort 234 5º1º" ,["674343536","937182323","345343434"]],
    ["Esther Flores Ruiz", "Numancia 345 10º A", ["657876543"]],
    ["Maria Lopez Vallejo", "Bonavista 43 3º3º" , ["667344556","937249898"]]
]

data = ""
menu00 = "my agenda".center(40,"*")+"\n" + "1)View Agenda\n2)New Contact\n3)Edit\n4)Delete Contact\n5)Search\n6)Exit"
menu03 = "1)Edit Address\n2)Edit Tfn\n3)Go Back"
menu032 = "1)Add Tfn\n2)Del Tfn\n3)Go Back"
menu05 = " My agenda ".center(40,"*") + "\n" +"1)Search By Name\n2)Search By Tfn\n3)Go Back"
cabecera_tabla = " Agenda ".center(70,"=")+"\n"+"{:30}{:20}{:>20}\n".format("Name","Address","Tfn") + "="*70+"\n"
flg_00 = True
flg_03 = False
flg_04 = False
flg_05 = False

salir = False
while not salir:
    while flg_00:
        print(menu00)
        opc = input("Option:\n")
        if not opc.isdigit():
            print("Non-Numeric Option ")
            input("Enter to continue")
        elif not int(opc)  in range(1,7):
            print("Option Out Of Range")
            input("Enter to continue")
        else:
            opc = int(opc)
            # ver agenda
            if opc == 1:
                data = ""
                for i in range(len(agenda)):
                    name = agenda[i][0]
                    address = agenda[i][1]
                    for j in range(len(agenda[i][2])):
                        if j == 0:
                            tfn = agenda[i][2][0]
                            data += "{:30}{:20}{:>20}\n".format(name, address, tfn)
                        else:
                            tfn = agenda[i][2][j]
                            data += " " * 50 + "{:>20}\n".format(tfn)
                        if j == len(agenda[i][2])-1:
                            data += "-" * 70 + "\n"
                print(cabecera_tabla + data)
                input("Enter To Continue")
            # nuevo contacto
            if opc == 2:
                print("New Contact")
                new_name = input("Name: ").title()
                new_address = input("Address: ").title()
                tfn_count= ""
                while not tfn_count.isdigit() or int(tfn_count) == 0:
                    tfn_count = input("How many different phone numbers?: ")
                    if not tfn_count.isdigit():
                        input("Not Numeric Answer\nEnter To Continue")
                    elif int(tfn_count) == 0:
                        input("Invalid Answer\nEnter To Continue")
                    else:
                        new_tfns = []
                        for i in range(int(tfn_count)):
                            new_tfn = ""
                            while not new_tfn.isdigit():
                                new_tfn = input(f"Phone Number {i+1}: ")
                                if not new_tfn.isdigit():
                                    input("Not Numeric Answer\nEnter To Continue")
                            new_tfns.append(new_tfn)
                new_contact = [new_name, new_address, new_tfns]
                for i in range(len(agenda)):
                    if agenda[i][0] >= new_contact[0]:
                        agenda.insert(i, new_contact)
                        break
                    elif i == len(agenda) - 1:
                        agenda.append(new_contact)
            # edit
            if opc == 3:
                flg_00 = False
                flg_03 = True
            # delete
            if opc == 4:
                flg_00 = False
                flg_04 = True
            # search
            if opc == 5:
                flg_00 = False
                flg_05 = True
            # exit
            if opc == 6:
                flg_00 = False
                salir = True

            # delete
            while flg_04:
                delete_menu = " Delete Contact ".center(50, "=") + "\n"
                for i in range(len(agenda)):
                    delete_menu += "{}. {:20}{:10}\n".format(i + 1, agenda[i][0], agenda[i][1])
                delete_menu += "{}. Go Back\n".format(i + 2)
                print(delete_menu)
                opc = input("Option:\n")
                if not opc.isdigit():
                    print("Non-Numeric Option ")
                    input("Enter to continue")
                elif not int(opc)  in range(1, len(agenda) + 2):
                    print("Option Out Of Range")
                    input("Enter to continue")
                else:
                    opc = int(opc)
                    if opc == len(agenda) + 1:
                        flg_00 = True
                        flg_04 = False
                    else:
                        agenda.pop(opc - 1)


            # Find
            while flg_05:
                print(menu05)
                opc = input("Option:\n")
                if not opc.isdigit():
                    print("Non-Numeric Option ")
                    input("Enter to continue")
                elif not int(opc) in range(1, 4):
                    print("Option Out Of Range")
                    input("Enter to continue")
                else:
                    opc = int(opc)
                    if opc == 3:
                        flg_05 = False
                        flg_00 = True
                    if opc == 1:
                        data = ""
                        cadena_buscar = input("Nombre a Buscar\n")

                        print(cabecera_tabla + data)
                        input("Enter To Continue")
                    if opc == 2:
                        data = ""
                        tfn_buscar = input("Tfn a buscar")


                        input("Enter To Continue")

            # Editar
            while flg_03:
                menu = "Edit Contact".center(40, "*") + "\n"

                #menu = menu + str(agenda.count(";") + 1) + ")Go Back"
                print(menu)
                opc = input("Option:\n")
                if not opc.isdigit():
                    print("Non-Numeric Option ")
                    input("Enter to continue")
                # elif not int(opc) in range(1, agenda.count(";") + 2):
                #     print("Option Out Of Range")
                #     input("Enter to continue")
                else:
                    opc = int(opc)

                    menu_editar_contacto = "1)Edit Address\n2)Add Tfn\n3)Del Tfn\n4)Exit"
                    flg_edit_contact = True
                    while flg_edit_contact:
                        print(menu_editar_contacto)
                        opc = input("Option:\n")
                        if not opc.isdigit():
                            print("Non-Numeric Option ")
                            input("Enter to continue")
                        elif not int(opc) in range(1, 5):
                            print("Option Out Of Range")
                            input("Enter to continue")
                        else:
                            print("Editar")