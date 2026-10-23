flg_00 = True
flg_03 = False
flg_04 = False
flg_05 = False
close = False
option = ""
main_menu = " Main Menu ".center(20,"=") + "\n1) See Contacts\n2) New Contact\n3) Edit Contact\n4) Delete Contact\n5) Search Contact\n6) Exit\n"
main_string = ""
table = ""
while not close:
    while flg_00:
        print(main_menu)
        option = input("Choose an option:\n")
        print("")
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
                    table = " Saved Contacts ".center(55,"=") + "\n" + " Name ".center(20,"-") + " Address ".center(20,"-") + " Phone(s) ".center(15,"-") + "\n"
                    for i in range(main_string.count(";")):
                        if i == 0:
                            start = 0
                            end = main_string.find(";")
                        else:
                            start = end + 1
                            end = main_string.find(";", start)
                        contact = main_string[start:end]
                        separator1 = contact.find("*")
                        separator2 = contact.find("*", separator1 + 1)
                        name = contact[:separator1]
                        address = contact[separator1 + 1:separator2]
                        phones = contact[separator2 + 1:]

                        for i in range(phones.count("#")):
                            if i == 0:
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
                while not number_numbers.isdigit() or number_numbers == "0":
                    number_numbers = input("How many different numbers would you like to save?: ")
                    if not number_numbers.isdigit():
                        input("You are supposed to input an amount here.\nPress enter to continue.\n")
                    elif number_numbers == "0":
                        input("You must save at least one number. Why else would you even be doing this?.\nPress enter to continue.\n")

                number_numbers = int(number_numbers)
                phones = ""
                for i in range(number_numbers):
                    phones += input("Phone number {}: ".format(i + 1)) + "#"
                main_string += name + "*" + address + "*" + phones + ";"
                input("New contact saved successfully.\nPress enter to go back.\n")

            #3) Edit Contact
            elif option == 3:
                if main_string == "":
                    input("This option will be enabled once you have introduced at least one contact.\nPress enter to continue.\n")
                else:
                    flg_00 = False
                    flg_03 = True

            #4) Delete Contact
            elif option == 4:
                if main_string == "":
                    input("This option will be enabled once you have introduced at least one contact.\nPress enter to continue.\n")
                else:
                    flg_00 = False
                    flg_04 = True

            #5) Search Contact
            elif option == 5:
                if main_string == "":
                    input(
                        "This option will be enabled once you have introduced at least one contact.\nPress enter to continue.\n")
                else:
                    flg_00 = False
                    flg_05 = True

            #6) Exit
            elif option == 6:
                ultimatum = input("Are you sure you want me to die?(Yes/No)\n")
                if ultimatum.lower() == "yes":
                    print("Until you run me again!")
                    flg_00 = False
                    close = True
                elif ultimatum.lower() == "no":
                    print("")
                else:
                    print("I guess that means you don't...\n")


        #Contact Editing Menu
        while flg_03:
            edit_menu1 = " Edit Contact ".center(30, "=") + "\n"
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
                edit_menu1 += "{}. {:20}{:10}\n".format(i + 1, name, address)
                if i == main_string.count(";") - 1:
                    edit_menu1 += "{}. Go Back".format(i + 2)
            print(edit_menu1)
            option3 = input("Option:\n")
            if not option3.isdigit():
                print("Non-numeric option.")
                input("Press enter to continue.\n")
            elif not int(option3) in range(main_string.count(";") + 2):
                print("Option out of range.")
                input("Press enter to continue.\n")
            else:
                option3 = int(option3)
                if option3 == main_string.count(";") + 1:
                    flg_03 = False
                    flg_00 = True
                else:
                    # this menu selects a contact
                    for i in range(option3):
                        if i == 0:
                            start = 0
                            end = main_string.find(";")
                        else:
                            start = end + 1
                            end = main_string.find(";", start)
                        contact = main_string[start:end]
                        name = contact[:contact.find("*")]
                        address = contact[contact.find("*") + 1: contact.find("*", contact.find("*") + 1)]
                    print("Contact chosen: ", contact)
                    edit_menu2 = "1) Edit Address\n2) Add Phone Number\n3) Delete Phone Number\n4) Go Back\n"
                    close3 = False
                    # this menu edits a specific contact
                    while not close3:
                        print(edit_menu2)
                        option = input("Option:\n")
                        if not option.isdigit():
                            print("Non-numeric option.")
                            input("Press enter to continue.\n")
                        elif not int(option) in range(1, 5):
                            print("Option out of range.")
                            input("Press enter to continue.\n")
                        else:
                            option = int(option)
                            #1) New Address
                            if option == 1:
                                new_address = input("New address: ")
                                contact = contact[:contact.find("*") + 1] + new_address + contact[
                                    contact.find("*", contact.find("*") + 1):]
                                print("Contact Modified: ", contact)
                                main_string = main_string[:start] + contact + main_string[end:]

                            #2) Add Phone Number
                            elif option == 2:
                                new_phone = input("New phone number: ")
                                contact += new_phone + "#"
                                print("Contact Modified: ", contact)
                                main_string = main_string[:start] + contact + main_string[end:]

                            #3) Delete Phone Number
                            elif option == 3:
                                delete_number_menu = ""
                                for i in range(contact.count("#")):
                                    if i == 0:
                                        phone_start = contact.find("*", contact.find("*") + 1) + 1
                                        phone_end = contact.find("#")
                                    else:
                                        phone_start = phone_end + 1
                                        phone_end = contact.find("#", phone_start)
                                    number = contact[phone_start:phone_end]
                                    delete_number_menu += "{}. {}\n".format(i + 1, number)
                                    if i == contact.count("#") - 1:
                                        delete_number_menu += "{}. Go Back\n".format(i + 2)
                                print(delete_number_menu)
                                option = input("Option:\n")
                                if not option.isdigit():
                                    print("Non-numeric option.")
                                    input("Press enter to continue.\n")
                                elif not int(option) in range(contact.count("#") + 2):
                                    print("Option out of range.")
                                    input("Press enter to continue.\n")
                                else:
                                    option = int(option)
                                    if option == main_string.count(";") + 1:
                                        flg_04 = False
                                        flg_00 = True
                                    else:
                                        phone_start = 0
                                        phone_end = 0
                                        # algoritmo que identifica un contacto específico i lo elimina
                                        for i in range(option):
                                            if i == 0:
                                                phone_start = contact.find("*", contact.find("*") + 1) + 1
                                                phone_end = contact.find("#")
                                            else:
                                                phone_start = phone_end + 1
                                                phone_end = contact.find("#", phone_start)
                                            number = contact[phone_start:phone_end]
                                        contact = contact[:phone_start] + contact[phone_end + 1:]
                                        main_string = main_string[:start] + contact + main_string[end:]
                                        print("Number deleted successfully.")
                                        print(contact)

                            elif option == 4:
                                close3 = True

        #Contact Deleting Menu
        while flg_04:
            delete_menu = " Delete Contact ".center(30,"=") + "\n"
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
                    delete_menu += "{}. Go Back\n".format(i + 2)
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
                    if main_string == "":
                        flg_04 = False
                        flg_00 = True

        #Contact Search Menu (work in progress)
        while flg_05:
            search_menu = " Search Menu ".center(20,"=") + "\n1) Search by name\n2) Search by address\n3) Search buy number\n4) Go Back\n"
            option = input("Option:\n")
            if not option.isdigit():
                print("Non-numeric option.")
                input("Press enter to continue.\n")
            elif not int(option) in range(1, 4):
                print("Option out of range.")
                input("Press enter to continue.\n")
            else:
                option = int(option)
                #if option == 1: