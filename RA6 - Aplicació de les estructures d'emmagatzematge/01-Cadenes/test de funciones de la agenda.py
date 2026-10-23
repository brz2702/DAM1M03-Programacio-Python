main_string = "Amrask*A's*112#221#332#;Agarwaen*G's*221#332#;"
flg_03 = True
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
            #this menu selects a contact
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
            edit_menu2 = "1) Edit Address\n2) Add Phone Number\n3) Delete Phone Number\n4) Go Back"
            exit3 = False
            #this menu edits a specific contact
            while not exit3:
                print(edit_menu2)
                option33 = input("Option:\n")
                if not option33.isdigit():
                    print("Non-numeric option.")
                    input("Press enter to continue.\n")
                elif not int(option33) in range(1, 5):
                    print("Option out of range.")
                    input("Press enter to continue.\n")
                else:
                    option33 = int(option33)
                    if option33 == 1:
                        new_address = input("New address: ")
                        contact = contact[:contact.find("*") + 1] + new_address + contact[contact.find("*", contact.find("*") +1 ):]
                        print("Contact Modified: ", contact)
                        main_string = main_string[:start] + contact + main_string[end:]
                    elif option33 == 2:
                        new_phone = input("New phone number: ")
                        contact += new_phone + "#"
                        print("Contact Modified: ", contact)
                        main_string = main_string[:start] + contact + main_string[end:]

                    elif option33 == 3:
                        delete_number_menu = ""
                        for i in range(contact.count("#")):
                            if i == 0:
                                start = contact.find("*", contact.find("*") + 1) + 1
                                end = contact.find("#")
                            else:
                                start = end + 1
                                end = contact.find("#", start)
                            number = contact[start:end]
                            delete_number_menu += "{}. {}\n".format(i + 1, number)
                            if i == contact.count("#") - 1:
                                delete_number_menu += "{}. Go Back".format(i + 2)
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
                                start = 0
                                end = 0
                                # algoritmo que identifica un contacto específico i lo elimina
                                for i in range(option):
                                    if i == 0:
                                        start = contact.find("*", contact.find("*") + 1) + 1
                                        end = contact.find("#")
                                    else:
                                        start = end + 1
                                        end = contact.find("#", start)
                                    number = contact[start:end]
                                contact = contact[:start] + contact[end + 1:]
                                main_string = main_string[:start] + contact + main_string[end:]
                                print("Number deleted successfully.")
                                print(contact)
                    elif option33 == 4:
                        exit3 = True