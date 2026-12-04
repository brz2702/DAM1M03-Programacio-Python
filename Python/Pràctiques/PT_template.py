leave = False
main_menu = ("ex1", "ex2", "ex3", "ex4")

def display_menu(menu, header):
    data = header
    for i in range(len(menu)):
        data += "\n" + f"{i + 1}) " + menu[i]
    data += "\n0) leave"
    while True:
        print(data, "Option:", sep="\n")
        option = check(mx = len(menu))
        if option is not None:
            return option

def check(mn = 0, mx = ""):
    argument = input()
    if not argument.isdigit():
        print("Non-Numeric Argument.")
        return None
    elif mx != "":
        if not int(argument) in range(mn, mx + 1):
            print("Argument Out Of Range.")
            return None
        else:
            return int(argument)
    else:
        return int(argument)

while not leave:
    opt = display_menu(main_menu, "PTXX".center(20, "-"))
    if opt == 0:
        print("You Left.")
        leave = True
    else:
        print(f"Running ex{opt}:")
        if opt == 1:
            print()
        input("Press Enter to Continue.")