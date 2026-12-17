#I reckon this would be way easier to program and more optimized if I remembered anything about object programming
import random
header0 = "Rousian Roulette".center(20, "=")
menu0 = ("New Game","Instructions","Leave")
leave = False

def display_menu(menu0, data):
    for i in range(len(menu0)):
        data += f"\n{i + 1}) " + menu0[i]
    while True:
        print(data)
        option = input("Option:\n")
        if not option.isdigit():
            print("Non-Numeric Option")
        elif not int(option) in range(1, len(menu0) + 1):
            print("Invalid Option")
        else:
            return int(option)
        break

def set_name(player):
    while True:
        player_name = input(f"Player{player}, Chose Your Name:\n")
        if player_name.isspace() or player_name == "":
            print("Your Name Cannot Be Blank")
        elif not player_name[:1].isalpha():
            print("Your Name's First Character Must Be A Letter")
        else:
            return player_name

def turn (player_name, opponent_name, player_HP, opponent_HP, live_round):
        self_shot = False
        print(f"{player_name}'s Turn.")
        #opponent_name[:1].capitalize() = the initial of opponent's name
        action = input(f"Y) Shoot Yourself\n{opponent_name[:1].capitalize()}) Shoot {opponent_name}\nYour Move: ")
        if action.upper() == "Y":
            input("You Aim The Gun To Your Head...")
            if live_round:
                player_HP -= 1
                if player_HP >= 1:
                    input(f"Your Head Was Blown To Pieces.\nSomehow, It Reassembles And You Arise Unharmed (kind of).\nYou Lost 1HP (HP left: {player_HP})")
                else:
                    input("You Died.")
            else:
                input("The Chamber Was Empty.\nYou Play Again.")
                self_shot = True

        elif action.upper() == opponent_name[:1].capitalize():
            input(f"You Aim The Gun To {opponent_name}'s Head...")
            if live_round:
                opponent_HP -= 1
                if opponent_HP >= 1:
                    input(
                        f"{opponent_name}'s Head Was Blown To Pieces.\nSomehow, It Reassembles And Arises Unharmed (kind of).\nThey Lost 1HP (HP left: {opponent_HP})")
                else:
                    input(f"{opponent_name}'s Head Was Blown To Pieces.\nVictory Achieved.")
            else:
                input(f"The Chamber Was Empty.\nYou Hand {opponent_name} The Gun.")
        else:
            input(
                f"You Chose Nothing. {opponent_name} Takes The Chance And Grabs The Gun.\nMaybe You Should Consider Acting Next Time.")
        return player_HP, opponent_HP, self_shot

while not leave:
    option = display_menu(menu0, header0)
    if option == 1:
        #Resetting Flags
        game_is_on = True
        player_turn = True

        #Loading Gun
        live_rounds = 0
        while not live_rounds in ["1", "2", "3", "4", "5"]:
            live_rounds = input("How Many Bullets?:\n")
            if not live_rounds in ["1", "2", "3", "4", "5"]:
                print("Choose 1, 2, 3, 4 or 5.")
        live_rounds = int(live_rounds)

        #Setting HPs
        while True:
            player_HP = input("How Much HP?(capped at 10):\n")
            if not player_HP.isdigit():
                print("Non-Numeric Option")
            elif int(player_HP) > 10:
                print("That Exceeds The HP Cap.")
            else:
                break

        player1_HP = int(player_HP)
        player2_HP = int(player_HP)

        #Player Name And Game Start
        player1_name = set_name(1)
        player2_name = set_name(2)

        #Randomizing First turn
        if random.randrange(2) == 0:
            player1_turn = True
        else:
            player1_turn = False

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
                    if player1_turn:
                        player1_HP, player2_HP, self_shot = turn(player1_name, player2_name, player1_HP, player2_HP, live_round)
                    else:
                        player2_HP, player1_HP, self_shot = turn(player2_name, player1_name, player2_HP, player1_HP, live_round)

                    if not self_shot:
                        player1_turn = not player1_turn
                    ammo.pop(0)

                    if player1_HP == 0 or player2_HP == 0:
                        game_is_on = False
                        if player1_HP == 0:
                            input(f"{player1_name} wins!")
                        else:
                            input(f"{player2_name} wins!")

    elif option == 2:
        print("The Rules".center(100, "="))
        print("Upon Starting A New Game, Each Player Will Enter A Name.",
              "You Will Then Chose How Many Bullets Will Be Loaded And How Much Health Both Of You Will Have.",
              "Each Turn, You Will Choose Whether Shooting Yourself Or Your Opponent.",
              "Shooting Yourself Without Taking Damage Grants An Additional Turn.",
              "Bullets Will Take Away 1HP (Obviously, 0HP Means Death).",sep = "\n")
        input("Press enter to head back.")

    elif option == 3:
        print("You Left.")
        leave = True