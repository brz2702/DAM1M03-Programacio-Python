flg0 = True
flg04 = False
flg05 = False
leave = False

menu0 = "Welcome to the User Management Program".center(50, "*") + "\n1)Create User\n2)Modify User\n3)Show Users\n4)Find Users\n5)List Users\n6)Exit"
menu04 = "1)Find Users by DNI\n2)Find Users by Name\n3)Go Back"
menu05 = "1)List Users by DNI\n2)List Users by Name\n3)List Users by Address\n4)List Users by Total Purchase\n5)Go Back"
menu_list = ""*90 + "\n{:10}{:25}{:25}{:15}{:>15}\n".format("DNI", "Nombre", "Direccion", "Tfn","Total Compras") + ""*90 + "\n"
DniLetters = ('T','R','W','A','G','M','Y','F','P','D','X','B','N','J','Z','S','Q','V','H','L','C','K','E')
user1 = {"name":"Pedro Javier Morales",  "address": "Flores 36 8º 2º", "tfn":["+0034345345345"],"purchases":[1234,423,23]}
user2 = {"name":"Maite Lopez Miravet", "address":"Balmes 31 1º 2º","tfn":["+0034234234235","+0034239999235"],"purchases":[12344]}
user3 = {"name":"Marta Garcia Suarez",  "address":"Valencia 21 3º 1º","tfn": ["+0075766576575"],"purchases":[34,423,23,6]}
users = {"47474747X":user1,"24536425T":user2,"76767676H":user3}

while not leave:
    while flg0:
        print(menu0)
        option = input("Option:\n")

        if not option in ["1", "2", "3", "4", "5", "6"]:
            input("Invalid Option\nEnter to Continue...")

        else:
            if option == "3":
                data = "*" * 90 + "\n" + ("{:10}{:25}{:25}{:17}{:>13}").format("Dni", "Name", "Address", "Tfn", "Purchase Total") + "\n" + "*" * 90 + "\n\n"

                for i in users:
                    data = ""
                    for user in users:
                        purchase_total = 0
                        for j in range(len(users[i]["purchases"])):
                            purchase_total += users[i]["purchases"][j]

                    for j in range(len(users[i]["tfn"])):
                        tfn = users[i]["tfn"][j]
                        if j == 0:
                            data += ("{:10}{:25}{:25}{:17}{:>13}").format(i, users[i]["name"], users[i]["address"], tfn, purchase_total) + "\n"
                        else:
                            data += "{:60}{}".format("", users[i]["tfn"][j]) + "\n"

                    data += "-" * 90 + "\n"

                print(data)

            elif option == "4":
                flg0 = False
                flg04 = True

            elif option == "5":
                flg0 = False
                flg05 = True
            elif option == "6":
                flg0 = False
                leave = True

    while flg04:
        print(menu04)
        option = input("Option:\n")
        if not option in ["1", "2", "3"]:
            input("Invalid Option\nEnter to Continue...")
        else:
            if option == "1":
                print()

            elif option == "3":
                flg04 = False
                flg0 = True

    while flag_05:
        print(menu05)
        opt = input("Option: ")
        if not opt.isdigit() or int(opt) not in range(1, 7):
            print("Invalid Option")
            input("Press any key to continue")
        else:
            opt = int(opt)
            if opt == 1:
                users_dni = list(users.keys())
                for j in range(len(users_dni) - 1):
                    for i in range(len(users_dni) - 1 - j):
                        if users_dni[i] > users_dni[i + 1]:
                            aux = users_dni[i]
                            users_dni[i] = users_dni[i + 1]
                            users_dni[i + 1] = aux
                data = ""
                for dni in users_dni:
                    totalb = 0
                    name = users[dni]["nombre"]
                    address = users[dni]["direccion"]
                    buy_list = users[dni]["compras"]
                    for buy in buy_list:
                        totalb = totalb + buy
                    tfns = users[dni]["tfn"]
                    for i in range(len(tfns)):
                        if i == 0:
                            data = data + "{:10}{:25}{:25}{:15}{:>15}\n".format(dni, name, address, tfns[i], totalb)
                        else:
                            data = data + "{:60}{:15}\n".format("", tfns[i])
                    data = data + "-" * 90 + "\n"
                print(menu_list + data)
                input("Press any key to continue")

            elif opt == 2:
                users_dni = list(users.keys())
                for j in range(len(users_dni) - 1):
                    for i in range(len(users_dni) - 1 - j):
                        if users[users_dni[i]]["nombre"] > users[users_dni[i + 1]]["nombre"]:
                            aux = users_dni[i]
                            users_dni[i] = users_dni[i + 1]
                            users_dni[i + 1] = aux
                data = ""
                for dni in users_dni:
                    totalb = 0
                    name = users[dni]["nombre"]
                    address = users[dni]["direccion"]
                    buy_list = users[dni]["compras"]
                    for buy in buy_list:
                        totalb = totalb + buy
                    tfns = users[dni]["tfn"]
                    for i in range(len(tfns)):
                        if i == 0:
                            data = data + "{:10}{:25}{:25}{:15}{:>15}\n".format(dni, name, address, tfns[i], totalb)
                        else:
                            data = data + "{:60}{:15}\n".format("", tfns[i])
                    data = data + "-" * 90 + "\n"
                print(menu_list + data)
                input("Press any key to continue")

            elif opt == 3:
                users_dni = list(users.keys())
                for j in range(len(users_dni) - 1):
                    for i in range(len(users_dni) - 1 - j):
                        if users[users_dni[i]]["direccion"] > users[users_dni[i + 1]]["direccion"]:
                            aux = users_dni[i]
                            users_dni[i] = users_dni[i + 1]
                            users_dni[i + 1] = aux
                data = ""
                for dni in users_dni:
                    totalb = 0
                    name = users[dni]["nombre"]
                    address = users[dni]["direccion"]
                    buy_list = users[dni]["compras"]
                    for buy in buy_list:
                        totalb = totalb + buy
                    tfns = users[dni]["tfn"]
                    for i in range(len(tfns)):
                        if i == 0:
                            data = data + "{:10}{:25}{:25}{:15}{:>15}\n".format(dni, name, address, tfns[i], totalb)
                        else:
                            data = data + "{:60}{:15}\n".format("", tfns[i])
                    data = data + "-" * 90 + "\n"
                print(menu_list + data)
                input("Press any key to continue")

            elif opt == 4:
                users_dni = list(users.keys())
                total_buy = {}
                for dni in users:
                    total_buy[dni] = 0
                    for buy in users[dni]["compras"]:
                        total_buy[dni] = total_buy[dni] + buy
                for j in range(len(users_dni) - 1):
                    for i in range(len(users_dni) - 1 - j):
                        # buy_list = users[users_dni[i]]["compras"]
                        # totalb = 0
                        # totalb2 = 0
                        # for buy in buy_list:
                        #     totalb = totalb + buy
                        # buy_list2 = users[users_dni[i + 1]]["compras"]
                        # for buy in buy_list2:
                        #     totalb2 = totalb2 + buy
                        if total_buy[users_dni[i]] < total_buy[users_dni[i + 1]]:
                            aux = users_dni[i]
                            users_dni[i] = users_dni[i + 1]
                            users_dni[i + 1] = aux
                data = ""
                for dni in users_dni:
                    totalb = 0
                    name = users[dni]["nombre"]
                    address = users[dni]["direccion"]
                    buy_list = users[dni]["compras"]
                    for buy in buy_list:
                        totalb = totalb + buy
                    tfns = users[dni]["tfn"]
                    for i in range(len(tfns)):
                        if i == 0:
                            data = data + "{:10}{:25}{:25}{:15}{:>15}\n".format(dni, name, address, tfns[i], totalb)
                        else:
                            data = data + "{:60}{:15}\n".format("", tfns[i])
                    data = data + "-" * 90 + "\n"
                print(menu_list + data)
                input("Press any key to continue")

            else:
                flag_05 = False
                flag_00 = True