import random
leave = False
main_menu = ("ex1", "ex2", "ex3", "ex4", "ex5")
ex5_menu = ("a", "b", "c", "d", "e", "Reroll Grades")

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

############################################ex1 functions###########################################
def three_lines():
    print("\n"*3)

def nine_lines():
    three_lines()
    three_lines()
    three_lines()

def clean_screen():
    print("\n"*25)

def concatenate_n_times(c, n):
    return c * n

############################################ex2 functions###########################################
currency = (500, 200, 100, 50, 20, 10, 5, 2, 1)

def currency_minmaxing(x, c):
    exchange = ""
    for i in c:
        if x // i > 0:
            if i in [1, 2]:
                exchange += f"{x // i} {i}€ Coin(s).\n"
            else:
                exchange += f"{x // i} {i}€ Bill(s).\n"
            x -= i * (x // i)
    return exchange

############################################ex3 functions###########################################
def alphabetic_word_check(w):
    decomposition = []
    for i in range(len(w)):
        decomposition.append(w[i:i + 1])
    for i in range(1, len(decomposition)):
        if decomposition[i - 1] > decomposition[i]:
            return "You Did Not Write An Alphabetical Word."
    return "You Wrote An Alphabetical Word."

############################################ex4 functions###########################################
#I Swear I Did Something Like This On A Previous PT. How Original.
def random_list_generation():
    random_list = []
    for i in range(50):
        random_list.append(random.randrange(0, 100))
    return random_list

def intersection_printer(list1, list2):
    print(f"Random List 1: {list1}", f"Random List 2: {list2}", sep="\n")
    intersection = []
    for i in list1:
        for j in list2:
            if i == j and not i in intersection:
                intersection.append(i)

    if len(intersection) == 0:
        return None
    else:
        return intersection

############################################ex5 functions###########################################

####################################################################################################

while not leave:
    opt = display_menu(main_menu, "PT21".center(20, "-"))
    if opt == 0:
        print("You Left.")
        leave = True
    else:
        print(f"Running ex{opt}:")
        if opt == 1:
            clean_screen()
            ex1_string = input("Write Down A String:\n")
            while True:
                print("How Many Times Would You Like To Concatenate It?")
                concatenations = check()
                if concatenations is not None:
                    break
                else:
                    print("Try Again.")
            print("Resulting String:", concatenate_n_times(ex1_string, concatenations), sep="\n")

        elif opt == 2:
            while True:
                print("Input A Whole Amount Of €.")
                amount = check()
                if amount is not None:
                    break
                else:
                    print("Try Again.")
            print(currency_minmaxing(amount, currency))

        elif opt == 3:
            while True:
                word = input("Write Down A Word:\n")
                if word.isalpha():
                    break
                else:
                    print("You Are Supposed To Write A Word (Only Alphabetical Characters).")
            print(alphabetic_word_check(word))

        elif opt == 4:
            print("Intersection Between Lists:", intersection_printer(random_list_generation(), random_list_generation()))

        elif opt == 5:
            while True:
                opt5 = display_menu(ex5_menu, "PT21: ex5".center(20, "-") + "\n" + "(Grades Are Randomized)".center(20))
                if opt5 == 0:
                    print("Heading Back To Main Menu.")
                    break
                elif opt5 != 6:
                    print(f"Running part {ex5_menu[opt5 - 1]}:")
                input("Press Enter to Continue.")
        input("Press Enter to Continue.")