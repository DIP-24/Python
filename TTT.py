# Tic-Tac-Toe game in Python

def print_board(board):
    """Prints the Tic-Tac-Toe board with evenly spaced cells."""
    row_sep = "---+---+---"
    for idx, row in enumerate(board):
        # Each cell is padded to the same width for symmetry
        print("|".join(f" {cell} " for cell in row))
        if idx < 2:
            print(row_sep)

def check_winner(board, player):
    """Checks if a player has won the game."""
    # Check rows, columns, and diagonals
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):  # Rows
            return True
        if all(board[j][i] == player for j in range(3)):  # Columns
            return True
        if all(board[i][i] == player for i in range(3)):  # Main diagonal
            return True
        if all(board[i][2-i] == player for i in range(3)):  # Other diagonal
            return True
    return False

def is_full(board):
    """Checks if the board is full."""
    return all(cell != " " for row in board for cell in row)

def play_tic_tac_toe():
    """Main function to play Tic-Tac-Toe."""
    board = [[" " for _ in range(3)] for _ in range(3)]
    players = ["X", "O"]
    turn = 0

    while True:
        print_board(board)
        player = players[turn % 2]
        print(f"Player {player}, enter your move (row and column: 1-3 1-3): ")

        try:
            row, col = map(int, input().split())
            row, col = row - 1, col - 1

            if board[row][col] != " ":
                print("Cell already taken! Try again.")
                continue

            board[row][col] = player

            if check_winner(board, player):
                print_board(board)
                print(f"Player {player} wins!")
                break

            if is_full(board):
                print_board(board)
                print("It's a tie!")
                break

            turn += 1

        except (ValueError, IndexError):
            print("Invalid input! Enter row and column as two numbers (1-3).")


play_tic_tac_toe()
