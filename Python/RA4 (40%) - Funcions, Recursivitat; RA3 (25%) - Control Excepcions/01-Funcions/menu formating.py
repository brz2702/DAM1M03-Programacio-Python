menu0 = ("Create User","Modify User","Show Users","Find Users","List Users","Exit")

def display_menu(menu0):
    data = ""
    for i in range(len(menu0)):
        data += f"{i + 1}) " + menu0[i] + "\n"
    while True:
        print(data)
        option = input("Option:\n")
        if not option.isdigit():
            print("Non-Numeric Option")
        elif not int(option) in range(1, len(menu0) + 1):
            print("Invalid Option")
        else:
            return int(option)

print("Option chosen", display_menu(menu0))