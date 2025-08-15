#simple tic tac toe game in python

# this makes the empty board at start
board = [" " for i in range(9)]

def show_board():
    print("\n")
    for r in range(3):
        print(" " + board[3*r] + " | " + board[3*r+1] + " | " + board[3*r+2])
        if r < 2:
            print("---+---+---")
    print("\n")

# to check if someone wins
def check_winner(symbol):
# all the win positions
    wins = [
        [0,1,2], [3,4,5], [6,7,8], # rows
        [0,3,6], [1,4,7], [2,5,8], # columns
        [0,4,8], [2,4,6]           # diagonals
    ]
    for w in wins:
        if board[w[0]] == board[w[1]] == board[w[2]] == symbol:
            return True
    return False

def check_draw():
    return " " not in board

player = "X"  
while True:
    show_board()
    try:
        move = int(input(f"Player {player}, choose spot (1-9): ")) - 1
    except:
        print("that is not a number")
        continue

    if move < 0 or move > 8 or board[move] != " ":
        print("can't go there, try again!")
        continue

    board[move] = player

    if check_winner(player):
        show_board()
        print(f"Player {player} won!")
        break

    if check_draw():
        show_board()
        print("It's a tie!")
        break

    # swap player
    player = "O" if player == "X" else "X"
