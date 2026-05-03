
# Task 6: More on Classes


class TictactoeException(Exception):
    # This creates our own custom exception type.
    def __init__(self, message):
        self.message = message
        super().__init__(message)


class Board:
    # Class variable: shared by all Board objects
    valid_moves = [
        "upper left", "upper center", "upper right",
        "middle left", "center", "middle right",
        "lower left", "lower center", "lower right"
    ]

    def __init__(self):
        # Create a 3x3 board filled with empty spaces
        self.board_array = [
            [" ", " ", " "],
            [" ", " ", " "],
            [" ", " ", " "]
        ]

        # X always starts first
        self.turn = "X"

        # Optional: store the last move
        self.last_move = None

    def __str__(self):
        lines = []
        lines.append(
            f" {self.board_array[0][0]} | {self.board_array[0][1]} | {self.board_array[0][2]} \n")
        lines.append("-----------\n")
        lines.append(
            f" {self.board_array[1][0]} | {self.board_array[1][1]} | {self.board_array[1][2]} \n")
        lines.append("-----------\n")
        lines.append(
            f" {self.board_array[2][0]} | {self.board_array[2][1]} | {self.board_array[2][2]} \n")
        return "".join(lines)

    def move(self, move_string):
        # Check if the move is valid
        if move_string not in Board.valid_moves:
            raise TictactoeException("That's not a valid move.")

        # Convert move string into board position
        move_index = Board.valid_moves.index(move_string)
        row = move_index // 3
        column = move_index % 3

        # Check if the spot is already taken
        if self.board_array[row][column] != " ":
            raise TictactoeException("That spot is taken.")

        # Put X or O on the board
        self.board_array[row][column] = self.turn

        # Store the last move
        self.last_move = move_string

        # Change turns
        if self.turn == "X":
            self.turn = "O"
        else:
            self.turn = "X"

    def whats_next(self):
        # Check rows
        for i in range(3):
            if self.board_array[i][0] != " ":
                if self.board_array[i][0] == self.board_array[i][1] == self.board_array[i][2]:
                    return True, f"{self.board_array[i][0]} has won"

        # Check columns
        for i in range(3):
            if self.board_array[0][i] != " ":
                if self.board_array[0][i] == self.board_array[1][i] == self.board_array[2][i]:
                    return True, f"{self.board_array[0][i]} has won"

        # Check diagonals
        if self.board_array[1][1] != " ":
            if self.board_array[0][0] == self.board_array[1][1] == self.board_array[2][2]:
                return True, f"{self.board_array[1][1]} has won"

            if self.board_array[0][2] == self.board_array[1][1] == self.board_array[2][0]:
                return True, f"{self.board_array[1][1]} has won"

        # Check if board is full
        board_is_full = True

        for row in self.board_array:
            for space in row:
                if space == " ":
                    board_is_full = False

        if board_is_full:
            return True, "Cat's Game"

        # If no winner and board is not full, continue game
        return False, f"{self.turn}'s turn"


# Mainline code: Play the game

board = Board()
game_over = False

print("Welcome to Tic Tac Toe!")
print("Valid moves are:")
print(Board.valid_moves)
print()

while not game_over:
    print(board)

    move_string = input(f"{board.turn}'s turn. Enter your move: ")

    try:
        board.move(move_string)
    except TictactoeException as error:
        print(error.message)
        print("Please try again.")
        continue

    game_over, message = board.whats_next()
    print(message)

print(board)
print("Game over!")
