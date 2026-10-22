flg_00 = True
flg_04 = False
flg_05 = False
exit = False
option = ""
main_menu = " Main Menu ".center(20,"=") + "\n1) See Contacts\n2) New Contact\n3) Edit Contact\n4) Delete Contact\n5) Search Contact\n6) Exit\n"
main_string = ""
table = ""
while not exit:
    while flg_00:
        print(main_menu)
        option = input("Choose an option:\n")
        if not option.isdigit() or 1 > int(option) or int(option) > 6:
            print("You are supposed to choose between 1 and 6.")
            input("Press enter to continue.\n")
        else:
            option = int(option)
            #1) See Contacts
            if option == 1:
                if main_string == "":
                    print("Contacts you save will show up here.\n(No contacts have been saved yet)")
                else:
                    table = " Saved Contacts ".center(55,"=") + "\n"
                    for i in range(main_string.count(";")):
                        if i == 0:
                            start = 0
                            end = main_string.find(";")
                        else:
                            start = end + 1
                            end = main_string.find(";", start)
                        contact = main_string[start:end]
                        name = contact[:contact.find("*")]
                        address = contact[contact.find("*") + 1: contact.find("*", contact.find("*") + 1)]
                        phones = contact[contact.find("*", contact.find("*") + 1) +1 : contact.find(";")]
                        for j in range(phones.count("#") + 1):
                            if j == 0:
                                phone_start = 0
                                phone_end = phones.find("#")
                                phone = phones[phone_start:phone_end]
                                table += "{:20}{:20}{:>15}\n".format(name, address, phone)
                            else:
                                phone_start = phone_end + 1
                                phone_end = phones.find("#", phone_start)
                                phone = phones[phone_start:phone_end]
                                table += "{:20}{:20}{:>15}\n".format("", "", phone)
                    print(table)
                input("Press enter to go back.\n")

            #2) New Contact
            elif option == 2:
                name = input("Name: ")
                address = input("Address: ")
                number_numbers = ""
                while not number_numbers.isdigit():
                    number_numbers = input("How many different numbers would you like to save?: ")
                    if not number_numbers.isdigit():
                        print("You are supposed to input an amount here.\n")
                number_numbers = int(number_numbers)
                phones = ""
                for i in range(number_numbers):
                    phones += input("Phone number {}: ".format(i + 1)) + "#"
                main_string += name + "*" + address + "*" + phones + ";"
                print(main_string)
                input("New contact saved successfully.\nPress enter to go back.\n")

            #3) Edit Contact
            #elif option == 3:

            #4) Delete Contact
            elif option == 4:
                flg_00 = False
                flg_04 = True
            #5) Search Contact
            elif option == 5:
                flg_00 = False
                flg_05 = True

            #6) Exit
            elif option == 6:
                print("You left.")
                exit = True

        #Contact Deleting Menu
        while flg_04:
            delete_menu = " Delete Contact ".center(30,"=") + "\n"
            if main_string == "":
                input("This option will be enabled once you have introduced at least one contact.\nPress enter to continue.\n")
                flg_04 = False
                flg_00 = True
            else:
                for i in range(main_string.count(";")):
                    if i == 0:
                        start = 0
                        end = main_string.find(";")
                    else:
                        start = end + 1
                        end = main_string.find(";", start)
                    contact = main_string[start:end]
                    name = contact[:contact.find("*")]
                    address = contact[contact.find("*") + 1: contact.find("*", contact.find("*") + 1)]
                    delete_menu += "{}. {:20}{:10}\n".format(i + 1, name, address)
                    if i == main_string.count(";") - 1:
                        delete_menu += "{}. Exit".format(i + 2)
                print(delete_menu)
                option4 = input("Option:\n")
                if not option4.isdigit():
                    print("Non-numeric option.")
                    input("Press enter to continue.\n")
                elif not int(option4) in range(main_string.count(";") + 2):
                    print("Option out of range.")
                    input("Press enter to continue.\n")
                else:
                    option4 = int(option4)
                    if option4 == main_string.count(";") + 1:
                        flg_04 = False
                        flg_00 = True
                    else:
                        start = 0
                        end = 0
                        #algoritmo que identifica un contacto específico i lo elimina
                        for i in range(option4):
                            if i == 0:
                                start = 0
                                end = main_string.find(";")
                            else:
                                start = end + 1
                                end = main_string.find(";", start)
                            contact = main_string[start:end]
                        main_string = main_string[:start] + main_string[end + 1:]
                        input("Contact deleted successfully.\nPress enter to continue.\n")

        #Contact Search Menu
        while flg_05:
            print(" Search Menu ".center(20,"=") + "\n1) Search by name\n2) Search by address\n3) Search buy number\n4) Go Back\n")
            option5 = input("Option:\n")
            if not option5.isdigit():
                print("Non-numeric option.")
                input("Press enter to continue.\n")
            elif not int(option5) in range(1, 4):
                print("Option out of range.")
                input("Press enter to continue.\n")
            else:
                option5 = int(option5)