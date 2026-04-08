# In this script you can write your code.
# Start by writing all the functions.
# In the last part after if __name__ == "__main__": you can call the functions to play your game.
# If you run `python tic_tac_toe.py` in the command line the game will start. Try it out! ;)

# Pseudocode:
# * **INPUT**: indicates a user will be inputting something
# * **OUTPUT**: indicates that an output will appear on the screen
# * **WHILE**: a loop (iteration that has a condition at the beginning)
# * **FOR**: a counting loop (iteration)
# * **REPEAT – UNTIL**: a loop (iteration) that has a condition at the end
# * **IF – THEN – ELSE**: a decision (selection) in which a choice is made
# * any instructions that occur inside a selection or iteration are usually indented


# We need a board, rules based game, 2 players X / O
#Create a 3x3 board filled with empty spaces
def generate_table():
    board = []
    for _ in range(3):
        row = []
        for _ in range(3):
            row.append(" ")
        board.append(row)
    return board
    

def print_table(board):
    print(" ")
    for row in board:
        print(row)
    print(" ")


def check_winner (board):
     # rows
    for row in board:
        if row[0] == row[1] == row[2] and row[0] != " ":
            return row[0]

    # columns
    for i in range(3):
        if board[0][i] == board[1][i] == board[2][i] and board[0][i] != " ":
            return board[0][i]

    # diagonal top-left to bottom-right
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != " ":
        return board[0][0]

    # diagonal top-right to bottom-left
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != " ":
        return board[0][2]

    return None


def game_over(board):
    # How do we know theres a winner?
    # We know its true when checkwinner -> Either X or O
    # We know its false when it  == None
    
    if check_winner(board) != None:
        return True
    
    # If a tie / draw if there is no winner 
    # If all positions are ocupied. 

    # loop -> through each position inside the board and check if != " "
    # Hint : 2 for loops
    #        Board[][]

    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                return False

    return True


# Tic-tac-toe game
if __name__ == "__main__":
    board = generate_table()
    current_player = "X"

    while not game_over(board):
        print_table(board)
        print(f"It is {current_player}'s turn!")

        while True:
            row_input = input("Row (0-2): ")
            col_input = input("Col (0-2): ")

            # 🔹 Check if inputs are numbers
            if not row_input.isdigit() or not col_input.isdigit():
                print("Please enter numbers only!")
                continue

            row = int(row_input)
            col = int(col_input)

            # 🔹 Range checks
            if row < 0 or row > 2:
                print("Invalid row input!")
                continue

            elif col < 0 or col > 2:
                print("Invalid col input!")
                continue

            # 🔹 Check if position is free
            elif board[row][col] != " ":
                print("Input position is not empty!")
                continue

            else:
                break

        board[row][col] = current_player

        if check_winner(board) is not None:
            break

        # 🔹 Switch player
        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"

    print_table(board)

    winner = check_winner(board)
    if winner is not None:
        print(f"Player {winner} has won!")
    else:
        print("It's a draw!")