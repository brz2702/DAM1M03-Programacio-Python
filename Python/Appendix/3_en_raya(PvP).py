import random

def display_board(matrix):
    display = ""
    for row in range(len(matrix)):
        for col in range(len(matrix)):
            display += matrix[row][col].rjust(3)
        display += "\n"
    return display

def change(matrix, square, turn):
    if not square.isdigit() or not int(square) in range(1, 10):
        print("You did nothing, which ends your turn.\nMaybe try doing something useful on your next turn.")
        return None
    else:
        square = int(square)
        if matrix[(square - 1)//3 ][square%3- 1] != "·":
            print("You had to select an unmarked square.\nRemember that on your next turn.")
            return None
        else:
            if turn == 0:
                matrix[(square - 1)//3][square%3- 1] = "X"
            else:
                matrix[(square - 1)//3][square%3- 1] = "O"
            return matrix

while True:
    if input('Enter to play (or input "leave" to leave): ') == "leave":
        break
    else:
        print("Then begin!\nWhoever plays first will be decided at random.\nNow, name yourselves:")
        board = [["·", "·", "·"], ["·", "·", "·"], ["·", "·", "·"]]
        the_game_is_on = True
        player1, player2 = input("Player 1 (X):"), input("Player 2 (O):")
        if random.randrange(2) == 0:
            player1_turn = True
            player2_turn = False
        else:
            player1_turn = False
            player2_turn = True
        while the_game_is_on:
            if player1_turn:
                current_player = 0
                print(f"{player1}'s turn.")
            else:
                current_player = 1
                print(f"{player2}'s turn.")
            print(display_board(board))
            changes = change(board, input("Choose an unmarked square to mark (number between 1 and 9)."), current_player)
            if changes != None:
                board = changes
            blanks = 0
            for i in range(len(board)):
                for j in range(len(board[i])):
                    if board[i][j] == "·":
                        blanks +=1
            if blanks == 0:
                print(display_board(board))
                the_game_is_on = False
                print("It's a tie!")

            for i in range(len(board)):
                if board[i][0] == board[i][1] == board[i][2] != "·" or board[0][i] == board[1][i] == board[2][i] != "·" or board[0][0] == board[1][1] == board[2][2] != "·" or board[0][2] == board[1][1] == board[2][0] != "·":
                    print(display_board(board))
                    the_game_is_on = False
                    if player1_turn:
                        print(f"{player1} wins!")
                    else:
                        print(f"{player2} wins!")
                    break

            player1_turn = not player1_turn
            player2_turn = not player2_turn