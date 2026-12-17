#I reckon this would be way easier to program and more optimized if I remembered anything about object programming
import random
header0 = "Rousian Roulette".center(20, "=")
menu0 = ("New Game","Instructions","Leave")
header_behavior = "Bot Behavior".center(20, "=")
behavior_menu = ("Random", "Aggressive", "Cold")
leave = False

def display_menu(menu0, data):
    for i in range(len(menu0)):
        data += f"\n{i + 1}) " + menu0[i]
    valid = False
    while not valid:
        print(data)
        option = input("Option:\n")
        if not option.isdigit():
            print("Non-Numeric Option")
        elif not int(option) in range(1, len(menu0) + 1):
            print("Invalid Option")
        else:
            valid = True
            return int(option)

while not leave:
    option = display_menu(menu0, header0)
    if option == 1:
        #Resetting Flags
        randomness = False
        aggression = False
        coldness = False
        game_is_on = True
        player_turn = True

        #Setting Bot Behavior
        bot_behavior = display_menu(behavior_menu, header_behavior)
        if bot_behavior == 1:
            randomness = True
        elif bot_behavior == 2:
            aggression = True
        elif bot_behavior == 3:
            coldness = True
        live_rounds = 0
        while not live_rounds in ["1", "2", "3", "4", "5"]:
            live_rounds = input("How Many Bullets?:\n")
            if not live_rounds in ["1", "2", "3", "4", "5"]:
                print("Choose 1, 2, 3, 4 or 5.")
        live_rounds = int(live_rounds)

        #Setting HP
        reasonable_HP = False
        while not reasonable_HP:
            player_HP = input("How Much HP?(capped at 10):\n")
            if not player_HP.isdigit():
                print("Non-Numeric Option")
            elif int(player_HP) > 10:
                print("That Exceeds The HP Cap.")
            else:
                reasonable_HP = True

        player_HP = int(player_HP)
        starting_HP = player_HP
        bot_HP = player_HP

        #Player Name And Game Start
        player = input("Chose A Name:\n")
        while game_is_on:
            # Loading The Barrel
            ammo = [0, 0, 0, 0, 0, 0]
            for i in range(live_rounds):
                chamber = random.randrange(6)
                while not ammo[chamber] == 0:
                    chamber = random.randrange(6)
                ammo[chamber] = 1
            input("The Gun Was Reloaded.")

            for i in range(len(ammo)):
                if game_is_on:
                    if ammo[0] == 1:
                        live_round = True
                    else:
                        live_round = False
                    if player_turn:
                        action = input("Y) Shoot Yourself\nB) Shoot The Bot\nYour Move: ")
                        if action.upper() == "Y":
                            input("You Aim The Gun To Your Head...")
                            if live_round:
                                if player_HP > 1:
                                    player_HP -= 1
                                    input(f"Your Head was Blown To Pieces.\nSomehow, It Reassembles And You Arise Unharmed (kind of).\nYou lost 1HP (HP left: {player_HP})")
                                else:
                                    input("You Died.")
                                    game_is_on = False
                                player_turn = False
                            else:
                                input("The Chamber Was Empty.\nYou Play Again.")

                        elif action.upper() == "B":
                            input("You Aim The Gun To Bot's Head...")
                            if live_round:
                                if bot_HP > 1:
                                    bot_HP -= 1
                                    input(f"The Bot's Head Was Blown To Pieces.\nSomehow, It Reassembles And It Arises Unharmed (kind of).\nIt lost 1HP (HP left: {bot_HP})")
                                else:
                                    input("The Bot's Head Was Blown To Pieces.\nVictory Achieved.")
                                    game_is_on = False
                            else:
                                input("The Chamber Was Empty.\nYou Hand The Bot The Gun.")
                            player_turn = False
                        else:
                            input("You Chose Nothing. The Bot Takes The Chance And Grabs The Gun.\nMaybe You Should Consider Acting Next Time.")
                            player_turn = False
                    else:
                        #Counting current live rounds
                        current_live_rounds = 0
                        for j in range(len(ammo)):
                            if ammo[j] == 1:
                                current_live_rounds += 1

                        #Bot action according to behavior
                        if current_live_rounds == 0:
                            bot_action = 0
                        elif randomness:
                            bot_action = random.randrange(2)
                        elif aggression:
                            bot_action = 1
                        elif coldness:
                            if current_live_rounds >= len(ammo) / 2:
                                bot_action = 1
                            else:
                                bot_action = 0

                        if bot_action == 0:
                            input("The Bot Aims The Gun To His Head...")
                            if live_round:
                                if bot_HP > 1:
                                    bot_HP -= 1
                                    input(f"The Bot Blew His Brains Off.\nSomehow, It Reassembles And It Arises Unharmed (kind of).\nIt lost 1HP (HP left: {bot_HP})")
                                else:
                                    input("The Bot Blew His Brains Off.\nVictory Achieved.")
                                    game_is_on = False
                                player_turn = True
                            else:
                                input("The Chamber Was Empty.\nThe Bot Plays Again.")

                        elif bot_action == 1:
                            input("The Bot Aims The Gun To Your Head...")
                            if live_round:
                                if player_HP > 1:
                                    player_HP -= 1
                                    input(f"Your Head was Blown To Pieces.\nSomehow, It Reassembles And You Arise Unharmed (kind of).\nYou lost 1HP (HP left: {player_HP})")
                                else:
                                    input("You Died.")
                                    game_is_on = False
                            else:
                                input("The Chamber Was Empty.\nThe Bot Hands You The Gun.")
                            player_turn = True
                    ammo.pop(0)

        if player_HP == starting_HP:
            input("Flawless Victory!")
        elif bot_HP == starting_HP:
            input("You Didn't Even Scratch The Bot.")

    elif option == 2:
        print("The Rules".center(100, "="))
        print("Upon Starting A New Game, You Will Enter A Name.",
              "Then, You Will Choose One Of Three Different Behaviours For The Bot:",
              "1) Random: Bot's Decisions Will Be Completely Randomized.",
              "2) Aggressive: The Bot Will Always Shoot At You.",
              "3) Cold: The Bot Will Use Probability To Calculate Who To Shoot.",
              "You Will Then Chose How Many Bullets Will Be Loaded And How Much Health Both Of You Will Have.",
              "Each Turn, You Will Choose Whether Shooting Yourself Or The Bot.",
              "Bullets Will Take Away 1HP (Obviously, 0HP Means Death).",
              "Shooting Yourself When The Chamber Is Empty Grants An Additional Turn.",
              "Shooting The Bot With An Empty Chamber Will End Your Turn And Begin The Bot's.",
              "Shooting Yourself Or The Bot With A Bullet Will End Your Turn.",
              "The Same Logic Applies To The Bot's Turns.", sep = "\n")
        input("Press enter to head back.")

    elif option == 3:
        print("You Left.")
        leave = True