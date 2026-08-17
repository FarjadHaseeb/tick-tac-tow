board = [" ", " ", " ",
         " ", " ", " ",
         " ", " ", " "]

def display_board():
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print()

def check_winner():
    combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for a, b, c in combinations:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]

    return None

player = "X"

for turn in range(9):
    display_board()

    position = int(input("Player " + player + ", enter position (1-9): ")) - 1

    if board[position] != " ":
        print("Position already taken!")
        continue

    board[position] = player

    winner = check_winner()

    if winner:
        display_board()
        print("Player", winner, "wins!")
        break

    player = "O" if player == "X" else "X"
else:
    display_board()
    print("It's a draw!")