flg0 = True
flg04 = False
flg05 = False
leave = False

menu0 = "Welcome to the User Management Program".center(50, "*") + "\n1)Create User\n2)Modify User\n3)Show Users\n4)Find Users\n5)List Users\n6)Exit"
menu04 = "1)Find Users by DNI\n2)Find Users by Name\n3)Go Back"
menu05 = "1)List Users by DNI\n2)List Users by Name\n3)List Users by Address\n4)List Users by Total Purchase\n5)Go Back"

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

    while flg05:
        print(menu05)
        option = input("Option:\n")
        if not option in ["1", "2", "3", "4", "5"]:
            input("Invalid Option\nEnter to Continue...")
        else:
            if option == "1":
                print("Listing Users by DNI")
                dni_list = list(users.keys())

                for step in range(len(dni_list) - 1):
                    for i in range(len(dni_list) - (step + 1)):
                        if dni_list[i] > dni_list[i + 1]:
                            aux = dni_list[i]
                            dni_list[i] = dni_list[i + 1]
                            dni_list[i + 1] = aux

                data = ""
                for dni in dni_list:
                    purchase_total = 0
                    for j in range(len(users[i]["purchases"])):
                        purchase_total += users[i]["purchases"][j]

                for j in range(len(users[i]["tfn"])):
                    tfn = users[i]["tfn"][j]
                    if j == 0:
                        data += ("{:10}{:25}{:25}{:17}{:>13}").format(i, users[i]["nombre"],users[i]["address"], tfn, purchase_total) + "\n"
                    else:
                        data += "{:60}{}".format("", users[i]["tfn"][j]) + "\n"

                data += "-" * 90 + "\n"
                print(data)

            elif option == "2":
                print("Listing Users by Name")
                dni_list = list(users.keys())

                for step in range(len(dni_list) - 1):
                    for i in range(len(dni_list) - (step + 1)):
                        if users[dni_list[i]]["name"] > users[dni_list[i + 1]]["name"]:
                            aux = dni_list[i]
                            dni_list[i] = dni_list[i + 1]
                            dni_list[i + 1] = aux

                data = ""
                for dni in dni_list:
                    purchase_total = 0
                    for j in range(len(users[i]["purchases"])):
                        purchase_total += users[i]["purchases"][j]

                for j in range(len(users[i]["tfn"])):
                    tfn = users[i]["tfn"][j]
                    if j == 0:
                        data += ("{:10}{:25}{:25}{:17}{:>13}").format(i, users[i]["nombre"], users[i]["address"], tfn, purchase_total) + "\n"
                    else:
                        data += "{:60}{}".format("", users[i]["tfn"][j]) + "\n"

                data += "-" * 90 + "\n"
                print(data)

            elif option == "3":
                print("Listing Users by Address")
                dni_list = list(users.keys())

                for step in range(len(dni_list) - 1):
                    for i in range(len(dni_list) - (step + 1)):
                        if users[dni_list[i]]["address"] > users[dni_list[i + 1]]["address"]:
                            aux = dni_list[i]
                            dni_list[i] = dni_list[i + 1]
                            dni_list[i + 1] = aux

                data = ""
                for dni in dni_list:
                    purchase_total = 0
                    for j in range(len(users[i]["purchases"])):
                        purchase_total += users[i]["purchases"][j]

                for j in range(len(users[i]["tfn"])):
                    tfn = users[i]["tfn"][j]
                    if j == 0:
                        data += ("{:10}{:25}{:25}{:17}{:>13}").format(i, users[i]["nombre"], users[i]["address"], tfn, purchase_total) + "\n"
                    else:
                        data += "{:60}{}".format("", users[i]["tfn"][j]) + "\n"

                data += "-" * 90 + "\n"
                print(data)

            elif option == "4":
                print("Listing Users by Total Purchase")
                dni_list = list(users.keys())

                for step in range(len(dni_list) - 1):
                    for i in range(len(dni_list) - (step + 1)):
                        i_purchases = 0
                        i_1_purchases = 0
                        for purchase in users[dni_list[i]]["purchases"]:
                                i_purchases += purchase
                        for purchase in users[dni_list[i + 1]]["purchases"]:
                                i_1_purchases += purchase
                        if i_purchases > i_1_purchases:
                            aux = dni_list[i]
                            dni_list[i] = dni_list[i + 1]
                            dni_list[i + 1] = aux

                data = ""
                for dni in dni_list:
                    purchase_total = 0
                    for j in range(len(users[i]["purchases"])):
                        purchase_total += users[i]["purchases"][j]

                for j in range(len(users[i]["tfn"])):
                    tfn = users[i]["tfn"][j]
                    if j == 0:
                        data += ("{:10}{:25}{:25}{:17}{:>13}").format(i, users[i]["nombre"], users[i]["address"], tfn, purchase_total) + "\n"
                    else:
                        data += "{:60}{}".format("", users[i]["tfn"][j]) + "\n"

                data += "-" * 90 + "\n"
                print(data)

            elif option == "5":
                flg05 = False
                flg0 = True