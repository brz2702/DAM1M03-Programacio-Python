# Crearem la següent aplicació que simularà un joc de daus.
# Començarem amb el següent menú:
#
# ============The Best Game In The World============
# 1)New Game
# 2)New Player
# 3)Show Ranking
# 4)Exit
#
# option:
#
# Es comprovarà que lopció introduïda per lusuari és correcta. En cas d'introduir un caràcter se'ns informarà que allò que s'ha introduït no és un caràcter numèric i es tornarà a mostrar al menú.
# En cas d'introduir una opció no vàlida, se'ns mostrarà un missatge informatiu conforme l'opció no és vàlida i es tornarà a mostrar al menú.
#
# Per jugar haurem de seleccionar l'opció 1 new game. Però abans haurem d'haver introduït
# un nom de jugador que seria lopció dos new player, En cas de no haver introduït un nom de jugador, se'ns mostrarà un missatge informatiu i es tornarà a mostrar el menú.
#
# El joc o sigui l'opció 1 new game serà un joc de daus on juga el jugador contra la màquina. El joc consisteix en el següent: Cada jugador llença quatre daus, si es treu quatre daus iguals
# el jugador sumarà a quinze punts i tornarà a tirar de nou- En cas de treure un trio, el jugador sumarà vuit punts i tornarà a tirar. En cas de treure una parella el jugador sumarà dos punts,
# una parella i dues parelles puntuen el mateix. Guanya el jugador que arribi a cinquanta punts.
# Si guanya el jugador, s'afegirà al ranking
import random
<<<<<<< Updated upstream
menu = "\n" + "The Best Game In The World".center(75,"=") + "\n1)New Game\n2)New Player\n3)Show Ranking\n4)Rules\n5)Toggle resolve option\n6)Exit\n"
rules = "\n" + "Rules".center(75,"=") + "\neach player trhows four d6s.\n- if a player rolls a quartet, they gain 15 points.\n- if a player rolls a trio, they gain 8 points.\n- if a player rolls at least one pair, they gain 2 points.\n- if each dice a player rolls has a different value, they gain no points.\nthe first player to get a score of 50 wins the game."
exit = False
resolve = True
player_name = ""
ranking = ""
while not exit:
    print(menu)
    option = input("option:\n")
    if not option.isdigit():
        print("\nyou were suposed to input a number, not a character.")
        input("\npress enter to continue.")
    elif int(option) < 1 or int(option) > 6:
        print("\nyou were supposed to input a number from 1 to 6.")
        input("\npress enter to continue.")
    else:
        option = int(option)
        if option == 1:
            if player_name == "":
                print("\nyou must enter a player's name first!")
                input("\npress enter to continue.")
            else:
                print("\nthe game begins!")
                player_score = 0
                player_round = 0
                bot_score = 0
                bot_round = 0
                round = 0
                while player_score < 50 and bot_score < 50:
                    if resolve:
                        input("\npress enter to resolve.\n")
                    round += 1
                    player_d1 = random.randint(1,6)
                    player_d2 = random.randint(1,6)
                    player_d3 = random.randint(1,6)
                    player_d4 = random.randint(1,6)
                    bot_d1 = random.randint(1,6)
                    bot_d2 = random.randint(1,6)
                    bot_d3 = random.randint(1,6)
                    bot_d4 = random.randint(1,6)
                    if player_d1 == player_d2 == player_d3 == player_d4:
                        player_score += 15
                        player_round = 15
                    elif player_d1 == player_d2 == player_d3 or player_d1 == player_d3 == player_d4 or player_d2 == player_d3 == player_d4:
                        player_score += 8
                        player_round = 8
                    elif player_d1 == player_d2 or player_d1 == player_d3 or player_d1 == player_d4 or player_d2 == player_d3 or player_d2 == player_d4 or player_d3 == player_d4:
                        player_score += 2
                        player_round = 2
                    else:
                        player_round = 0
                    if bot_d1 == bot_d2 == bot_d3 == bot_d4:
                        bot_score += 15
                        bot_round = 15
                    elif bot_d1 == bot_d2 == bot_d3 or bot_d1 == bot_d3 == bot_d4 or bot_d2 == bot_d3 == bot_d4:
                        bot_score += 8
                        bot_round = 8
                    elif bot_d1 == bot_d2 or bot_d1 == bot_d3 or bot_d1 == bot_d4 or bot_d2 == bot_d3 or bot_d2 == bot_d4 or bot_d3 == bot_d4:
                        bot_score += 2
                        bot_round = 2
                    else:
                        bot_round = 0
                    print(f"current round: {round}\n" + "{:20} rolled:{:4}{:4}{:4}{:4}".format(player_name,player_d1, player_d2, player_d3,player_d4) + "\n" + "{:20} rolled:{:4}{:4}{:4}{:4}".format("the bot", bot_d1, bot_d2, bot_d3, bot_d4))
                    print("Scores: {:20}: round = {:3}, total = {}\n".format(player_name, player_round, player_score) + "        {:20}: round = {:3}, total = {}".format("bot", bot_round, bot_score))
                if player_score == bot_score:
                    print("It was a tie!")
                elif player_score >= 50:
                    print(f"{player_name} wins!")
                    ranking += "{:20} won in {:3} rounds\n".format(player_name,round)
                else:
                    print("the bot wins!")
                input("\npress enter to return to the main menu.")
        elif option == 2:
            player_name = input("\nenter a player's name: ")
            print(f"the player's name is now {player_name}")
            input("\npress enter to return to the main menu.")
        elif option == 3:
            print("Ranking".center(75, "="))
            if ranking == "":
                print("\nthere are no scores registered yet. you must win a game first!")
            else:
                print(ranking)
            input("\npress enter to return to the main menu.")
        elif option == 4:
            print(rules)
            input("\npress enter to return to the main menu.")
        elif option == 5:
            print("\nafter every round, you will have to press enter to continue te game.\npress D in this menu to disable this option.\nif it is already disabled, press E to enable it.")
            if resolve:
                print("this option is currently enabled.")
            else:
                print("this option is currently disabled.")
            toggle = input()
            if toggle == "D" or toggle == "d":
                resolve = False
                print("this option is now disabled.")
            elif toggle == "E" or toggle =="e":
                resolve = True
                print("this option is now enabled.")
            else:
                print("you chose nothing.")
            input("\npress enter to return to the main menu.")
        elif option == 6:
            confirm = input("\nare you sure you want to exit the game?(Y/N)\n")
            if confirm == "Y" or confirm == "y":
                if player_name == "":
                    print("\nfarewell, nameless player!")
                else:
                    print(f"\nfarewell, {player_name}!")
                exit = True
=======
menu = "The Best Game In The World"
>>>>>>> Stashed changes
