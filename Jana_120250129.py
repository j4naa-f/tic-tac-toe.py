# Jana Fouly 120250129

# The three values a cell can hold.
EMPTY = " "
PLAYER1 = "X"
PLAYER2 = "O"

MODE_PLAYER_VS_PLAYER = "1"
MODE_PLAYER_VS_COMPUTER = "2"

def create_board():
    #Build and return a new empty 3 x 3 board.
    board = []
    for row in range(3):
        new_row = []
        for column in range(3):
            new_row.append(EMPTY)
        board.append(new_row)
    return board

def display_board(board):
    print()
    print("   1   2   3")
    for i, row in enumerate(board):
        print(i + 1, end=" ")
        for j, cell in enumerate(row):
            print(f" {cell} ", end="")
            if j < 2:
                print("|", end="")
        print()
        if i < 2:
            print("  ---+---+---")
    print()

    print()

def get_lines(board):
    # Return every straight line of three cells that can win the game
    lines = []

    for row in board:
        lines.append(row)

    for column_index in range(3):
        column = []
        for row in board:
            column.append(row[column_index])
        lines.append(column)

    first_diagonal = []
    second_diagonal = []
    for row_index, row in enumerate(board):
        first_diagonal.append(row[row_index])
        second_diagonal.append(row[2 - row_index])
    lines.append(first_diagonal)
    lines.append(second_diagonal)

    return lines


def check_winner(board, mark):
    #Return True if this mark has three of its cells in one line
    
    for line in get_lines(board):
        all_mark = True
        for cell in line:
            if cell != mark:
                all_mark = False
        if all_mark:
            return True
    return False


def is_board_full(board):
    # Return True if there are no empty cells left on the board.
    for row in board:
        for cell in row:
            if cell == EMPTY:
                return False
    return True

def get_move(board, question):

    # Ask the player for a row and a column, and return them as zero-based indexes, for example (1, 2).

    while True:
        text = input(question)

        # split() breaks "2 3" into ["2", "3"] and ignores extra spaces.
        parts = text.split()

        # The player must type exactly two numbers.
        if len(parts) != 2:
            print("Please enter two whole numbers between 1 and 3, separated by a space.")
            continue

        # int() raises ValueError if the text is not a whole number.
        try:
            row = int(parts[0])
            column = int(parts[1])
        except ValueError:
            print("Please enter two whole numbers between 1 and 3.")
            continue

        # The board is 3 x 3, so only 1 to 3 are real coordinates.
        if row < 1 or row > 3 or column < 1 or column > 3:
            print("Row and column must be between 1 and 3.")
            continue

        # Convert from the numbers the player sees to list indexes.
        row = row - 1
        column = column - 1

        if board[row][column] != EMPTY:
            print("That cell is already taken. Try again.")
            continue

        return row, column


def copy_board(board):
    """
    Return a copy of the board.
    The computer tests possible moves on a copy
    """
    new_board = []
    for row in board:
        new_row = []
        for cell in row:
            new_row.append(cell)
        new_board.append(new_row)
    return new_board


def find_winning_move(board, mark):
    
    # Return (row, column) if a winning cell exists, otherwise return None.

    for row in range(3):
        for column in range(3):
            if board[row][column] == EMPTY:
                test_board = copy_board(board)
                test_board[row][column] = mark
                if check_winner(test_board, mark):
                    return row, column
    return None


def cpu_move(board, cpu_mark, human_mark):
    
    # Choose the computer's move using the given rules:
    
    # A move that wins the game right now.
    move = find_winning_move(board, cpu_mark)
    if move is not None:
        return move

    # A move that stops the human from winning.
    move = find_winning_move(board, human_mark)
    if move is not None:
        return move

    # The centre cell.
    if board[1][1] == EMPTY:
        return 1, 1

    # Any free corner.
    corners = [(0, 0), (0, 2), (2, 0), (2, 2)]
    for row, column in corners:
        if board[row][column] == EMPTY:
            return row, column

    # Any free cell at all.
    for row in range(3):
        for column in range(3):
            if board[row][column] == EMPTY:
                return row, column

    # The board is full, so there is nothing to play.
    return None

def play_round(mode):

    # Play one complete round and return the result:

    board = create_board()
    display_board(board)

    current = PLAYER1   # X always starts
    round_over = False  # controls the while loop 
    result = "draw"

    while not round_over:
        # Ask the player for a move.
        if mode == MODE_PLAYER_VS_COMPUTER and current == PLAYER2:
            row, column = cpu_move(board, PLAYER2, PLAYER1)
            print("Computer plays row " + str(row + 1) + ", column " + str(column + 1) + ".")
        elif mode == MODE_PLAYER_VS_COMPUTER:
            row, column = get_move(board, "Your move (row column): ")
        elif current == PLAYER1:
            row, column = get_move(board, "Player 1 (X), your move (row column): ")
        else:
            row, column = get_move(board, "Player 2 (O), your move (row column): ")

        # Place the mark and show the board again.
        board[row][column] = current
        display_board(board)

        # Decide whether the round has finished.
        if check_winner(board, current):
            round_over = True
            if current == PLAYER1:
                result = "player1"
            else:
                result = "player2"
        elif is_board_full(board):
            round_over = True
            result = "draw"
        else:
            # Nobody has won and the board is not full, so switch players.
            if current == PLAYER1:
                current = PLAYER2
            else:
                current = PLAYER1

    return result

def create_scores():
    # Create a scoreboard with zero wins, losses and draws.
    return {"wins": 0, "losses": 0, "draws": 0}


def update_scores(scores, result):
    
    if result == "player1":
        scores["wins"] = scores["wins"] + 1
    elif result == "player2":
        scores["losses"] = scores["losses"] + 1
    else:
        scores["draws"] = scores["draws"] + 1


def show_result(result, mode):
    # Print who won the round.
    print()
    if result == "draw":
        print("It's a draw. Nobody wins this round.")
    elif result == "player1":
        if mode == MODE_PLAYER_VS_COMPUTER:
            print("You win this round!")
        else:
            print("Player 1 wins this round!")
    else:
        if mode == MODE_PLAYER_VS_COMPUTER:
            print("The computer wins this round.")
        else:
            print("Player 2 wins this round!")


def show_scoreboard(scores, mode):
    
    print()
    print("--- Scoreboard ---")
    if mode == MODE_PLAYER_VS_COMPUTER:
        print("Wins: " + str(scores["wins"])
              + "   Losses: " + str(scores["losses"])
              + "   Draws: " + str(scores["draws"]))
    else:
        print("Player 1 wins: " + str(scores["wins"])
              + "   Player 2 wins: " + str(scores["losses"])
              + "   Draws: " + str(scores["draws"]))
    print()

def choose_mode():

    mode = MODE_PLAYER_VS_PLAYER
    while True:
        print()
        print("Select mode:")
        print("1. Player vs. Player")
        print("2. Player vs. Computer")
        choice = input("Choice: ").strip()

        if choice == MODE_PLAYER_VS_PLAYER:
            mode = MODE_PLAYER_VS_PLAYER
            break
        if choice == MODE_PLAYER_VS_COMPUTER:
            mode = MODE_PLAYER_VS_COMPUTER
            break

        print("Please choose 1 or 2.")
    return mode


def ask_yes_no(question):
    
    while True:
        answer = input(question).strip().lower()
        if answer == "y":
            return True
        if answer == "n":
            return False
        print("Please answer y or n.")


def main():
    # Run the whole program: mode, rounds, scoreboard and replay
    print("=" * 40)
    print("          TIC - TAC - TOE")
    print("=" * 40)

    mode = choose_mode()
    scores = create_scores()
    round_number = 1
    playing = True  # this flag controls the replay loop

    while playing:
        print()
        print("--- Round " + str(round_number) + " ---")
        result = play_round(mode)
        update_scores(scores, result)
        show_result(result, mode)
        show_scoreboard(scores, mode)

        if ask_yes_no("Play again? (y/n): "):
            round_number = round_number + 1
        else:
            playing = False

    print("Thanks for playing.")


# This line makes sure the game only starts when the file is run directly.
if __name__ == "__main__":
    main()
