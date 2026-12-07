
import random

# Display the game board
def display_board(board):
    print()
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i+3]))
        if i < 6:
            print("---------")

# Check all 8 winning combinations
def check_winner(board, player):
    wins = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] == player:
            return True

    return False

# Computer player
def computer_move(board):

    # Step 1: Computer tries to win
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"

            if check_winner(board, "O"):
                print("Computer selected:", i + 1)
                return

            board[i] = " "

    # Step 2: Computer blocks Player X
    for i in range(9):
        if board[i] == " ":
            board[i] = "X"

            if check_winner(board, "X"):
                board[i] = "O"
                print("Computer blocked at:", i + 1)
                return

            board[i] = " "

    # Step 3: Computer selects a random free square
    free = [i for i in range(9) if board[i] == " "]

    if free:
        position = random.choice(free)
        board[position] = "O"
        print("Computer selected:", position + 1)

# Main game
def play_game():

    print("WELCOME TO TIC TAC TOE")
    print("1. Two Players")
    print("2. Play with Computer")

    mode = input("Choose mode (1 or 2): ")

    while mode not in ("1", "2"):
        print("Invalid choice! Enter 1 or 2.")
        mode = input("Choose mode (1 or 2): ")

    board = [" "] * 9
    player = "X"

    while True:

        display_board(board)

        # Computer turn
        if mode == "2" and player == "O":
            print("Computer's turn")
            computer_move(board)

        # Human player turn
        else:
            try:
                position = int(input(
                    f"Player {player}, enter position (1-9): "
                ))
            except ValueError:
                print("Please enter numbers only!")
                continue

            if position < 1 or position > 9:
                print("Invalid position! Try again.")
                continue

            if board[position - 1] != " ":
                print("Position already taken! Try again.")
                continue

            board[position - 1] = player

        # Check winner
        if check_winner(board, player):
            display_board(board)

            if mode == "2" and player == "O":
                print("Computer Wins!")
            else:
                print("Player", player, "Wins!")

            break

        # Check draw
        if " " not in board:
            display_board(board)
            print("It's a Draw!")
            break

        # Change player
        player = "O" if player == "X" else "X"


# Start the game
play_game()
