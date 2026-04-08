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

def generate_table_using_numbers():
    board = []
    row_1 = ["1","2","3"]
    row_2 = ["4","5","6"]
    row_3 = ["7","8","9"]
    board.append(row_1)
    board.append(row_2)
    board.append(row_3)

    return board

def print_table(board):
    print(" ")
    for row in board:
        print(row)
    print(" ")


def check_winner (board):
     # rows
    for row in board:
        if row[0] == row[1] == row[2] and row[0] in ["X", "O"]:
            return row[0]

    # columns
    for i in range(3):
        if board[0][i] == board[1][i] == board[2][i] and board[0][i] in ["X", "O"]:
            return board[0][i]

    # diagonal top-left to bottom-right
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] in ["X", "O"]:
        return board[0][0]

    # diagonal top-right to bottom-left
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] in ["X", "O"]:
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
            if board[i][j].isdigit():
                return False

    return True


# Tic-tac-toe game
if __name__ == "__main__":
    board = generate_table_using_numbers()
    current_player = "X"

    while not game_over(board):
        print_table(board)
        print(f"It is {current_player}'s turn!")

        while True:
            position_input = input("Choose a position (1-9): ")

            #  Check if input is a number
            if not position_input.isdigit():
                print("Please enter numbers only!")
                continue

            position = int(position_input)

            #  Check range 1–9
            if position < 1 or position > 9:
                print("Invalid input!")
                continue

            #  Convert to row/col
            # 
            row = (position - 1) // 3
            col = (position - 1) % 3

            #  Check if position is free
            if not board[row][col].isdigit():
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