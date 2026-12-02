leave = False
main_menu = ("ex1", "ex2", "ex3", "ex4", "ex5")

def display_menu(menu):
    data = "PT21".center(20, "-")
    for i in range(len(menu)):
        data += "\n" + f"{i + 1}) " + menu[i]
    data += "\n0) leave"
    while True:
        print(data, "Option:", sep="\n")
        option = check(mx = len(menu) + 1)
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

###########################################3ex1 functions###########################################
def three_lines():
    print("\n"*3)

def nine_lines():
    three_lines()
    three_lines()
    three_lines()

def clean_screen():
    print("\n"*25)

####################################################################################################

while not leave:
    opt = display_menu(main_menu)
    if opt == 0:
        print("You Left.")
        leave = True
    else:
        print(f"Running ex{opt}:")
        if opt == 1:
            print()
        input("Press Enter to Continue.")