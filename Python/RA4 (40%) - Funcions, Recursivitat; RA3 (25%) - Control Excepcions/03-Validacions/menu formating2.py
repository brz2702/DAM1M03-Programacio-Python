menu0 = ("Create User","Modify User","Show Users","Find Users","List Users","Exit")

def display_menu(tupla):
    try:
        if not type(tupla) == tuple:
            raise TypeError("Invalid Argument Type")
        data = ""
        for i in range(len(tupla)):
            data += f"{i + 1}) " + tupla[i] + "\n"
    except TypeError as e:
        print(e)

    while True:
        try:
            print(data)
            option = int(input("Option:\n"))
            if not int(option) in range(1, len(tupla) + 1):
                raise ZeroDivisionError("Option Out Of Range")
            return int(option)

        except ValueError:
            print("Non-Numeric Option")

        except ZeroDivisionError as e:
            print(e)

print("Option chosen", display_menu(menu0))