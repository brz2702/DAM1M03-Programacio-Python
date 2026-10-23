main_string = "Amrask*A's*112#221#332#;Agarwaen*G's*221#332#;"
flg_05 = True
while flg_05:
    search_menu = " Search Menu ".center(20, "=") + "\n1) Search by name\n2) Search by address\n3) Search buy number\n4) Go Back\n"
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