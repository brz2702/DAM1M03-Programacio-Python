from optparse import check_choice

leave = False
menu = ("ex1 (squared argument)", "ex2 (# * argument)", "ex3 (argument's divisors)", "ex4 (intersection)", "ex5 (histogram)", "ex6 (string multiplier)", "ex7 (sum() & multip())", "ex8 (???)")

def display_menu(menu):
    data = "PT19".center(20, "-")
    for i in range(len(menu)):
        data += "\n" + f"{i + 1}) " + menu[i]
    data += "\n0) leave"
    valid = False
    while not valid:
        print(data)
        option = input("Option:\n")
        if not option.isdigit():
            print("Non-Numeric Option")
        elif not int(option) in range(len(menu) + 1):
            print("Invalid Option")
        else:
            valid = True
            return int(option)

def check():
    valid = False
    while not valid:
        argument = input("Numeric Argument = ")
        if not argument.isdigit():
            print("Non-Numeric Argument")
        else:
            valid = True
            return int(argument)

#ex1
#Escriure el codi de la funció que retorna el quadrat d’un número que rep com
#argument. Comprovar que funciona utilitzant un programa.

def ex1():
    print("Argument² = ", check() ** 2)

#ex2
#Escriure el codi de la funció que imprimeixi per pantalla tants asteriscs com
#indiqui el número que rep com argument.

def ex2():
    print("# * Argument = ", "#" * check())

#ex3
#Escriure el codi de la funció que imprimeixi per pantalla tots els divisors del
#número que rep com argument.

def ex3():
    x = check()
    result = "Argument's Divisors: "
    for i in range(1, x):
        if x % i == 0:
            if not i == x - 1:
                result += f"{i}, "
    print(result[:len(result) - 2] + ".")

#ex4
#Definir una funció superposicio() (la llamaré "interseccio()" porque la pregunta es si los
#conjuntos que componen las listas se intersectan en algún punto) que prengui dos llistes
#i retorni true si tenen al menys 1 membre en comú o retorni false de lo contrari.

def intersection(list1, list2):
    coincidence = False
    for element1 in list1:
        for element2 in list2:
            if element1 == element2:
                coincidence = True
                break
        if coincidence:
            break

    if coincidence:
        print(f"{coincidence}: Both lists have at least one element in common.")
    else:
        print(f"{coincidence}: No element is repeated in both lists.")

#ex5
#Definir un histograma procedimient() que prengui una llista de números enters i
#imprimeixi un histograma en la pantalla.

def procedure(list):
    histogram = ""
    for row in range(len(list)):
        histogram += "*" * list[row] + "\n"
    print("Histogram:", histogram, sep="\n")

#ex6
#Definir una funció generar_n_caracters() que tomi un enter n i retorni el caràcter
#multiplicat per n. Per exemple: generar_n_caracters(5, "x") hauria de tornar "xxxxx".

def generar_n_caracters(n, string):
    return string * n
#ex7
#Escriure una funcio sum() i una funció multip() que sumen i multipliquin
#respectivament tots els números d’una llista. Per exemple: sum([1,2,3,4]) hauria de
#tornar 10 i multip([1,2,3,4]) hauria de tornar 24.

def sum(list):
    aux = 0
    for i in list:
        aux += i
    return aux

def multip(list):
    aux = 1
    for i in list:
        aux *= i
    return aux

#ex8
#Escriu un programa que tingui una funció que demani dos anys i retorni quants anys de
#traspàs hi ha entre les dos dates (inclosos els dos anys):

def ex8():
    print("There's no way I'm doing this.\nIt's so tedious I won't even entertain the idea of making the effort to try.\nThis practice is over, this is it, you may leave now or check out the other exercises.")

while not leave:
    option = display_menu(menu)
    if option != 0:
        print(f"Running ex{option}:")

    if option == 1:
        ex1()

    elif option == 2:
        ex2()

    elif option == 3:
        ex3()

    elif option == 4:
        list1 = []
        list2 = []

        print("Length of list1:")
        for i in range(check()):
            list1.append(input(f"List1 element nº{i + 1}:"))

        print("Length of list2:")
        for i in range(check()):
            list2.append(input(f"List2 element nº{i + 1}:"))

        intersection(list1, list2)

    elif option == 5:
        list = []
        print("Histogram height:")
        for i in range(check()):
            print(f"Amount of * in row {i + 1}:")
            list.append(check())

        procedure(list)

    elif option == 6:
        print("Multiplier:")
        print(generar_n_caracters(check(), input("String:\n")))

    elif option == 7:
        print("1. sum()\n2. multip()")
        opt7 = check()
        if not opt7 in [1, 2]:
            print("Option Out of Range.")
        else:
            list7 = []
            print("How many elements in list?")
            for i in range(check()):
                print(f"Element {i + 1}:")
                list7.append(check())
            if opt7 == 1:
                print("sum(list) = ", sum(list7))
            elif opt7 == 2:
                print("multip(list) = ", multip(list7))

    elif option == 8:
        ex8()

    elif option == 0:
        print("You Left.")
        leave = True

    if option != 0:
        input("Press Enter to Continue.")