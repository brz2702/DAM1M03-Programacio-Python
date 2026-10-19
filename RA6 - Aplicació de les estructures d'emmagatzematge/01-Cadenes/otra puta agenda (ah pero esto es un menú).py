exit = False
option = ""
main_menu = " Main Menu ".center(20,"=") + "\n1) See Contacts\n2) New Contact\n3) Edit Contact\n4) Delete Contact\n5) Search Contact\n6) Exit\n"
main_string = ""
while not exit:
    print(main_menu)
    option = input("Choose an option:\n")
    if not option.isdigit() or 1 <= int(option) <= 6:
        print("You are supposed to choose between 1 and 6.")
        input("Press enter to continue.\n")
    else:
        option = int(option)
        if option == 1:
            if main_string.isspace():
                print("Contacts you save will show up here.")
                input("Press enter to go back.\n")
            #else:

        elif option == 2:
            name = input("Name: ")
            address = input("Address: ")
            number_numbers = ""
            while not number_numbers.isdigit():
                number_numbers = input("How many different numbers would you like to save?: ")
                if not number_numbers.isdigit():
                    print("You are supposed to input an amount here.\n")
            number_numbers = int(number_numbers)
            for i in range(number_numbers):
                phone_number = input("Phone number {}: ".format(i))
        elif option == 3:

        elif option == 4:

        elif option == 5:

        elif option == 6:
            print("You left.")
            exit = True