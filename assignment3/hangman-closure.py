
# Task 4: Closure Practice

def make_hangman(secret_word):
    # This list belongs to the outer function.
    # The inner function will remember it.
    guesses = []

    def hangman_closure(letter):
        # Add each guessed letter to the guesses list
        guesses.append(letter)

        # Build the display word
        # If the letter was guessed, show it.
        # If not, show an underscore.
        display_word = ""

        for char in secret_word:
            if char in guesses:
                display_word += char
            else:
                display_word += "_"

        print(display_word)

        # If there are no underscores left,
        # the full word has been guessed.
        if "_" not in display_word:
            return True
        else:
            return False

    return hangman_closure


# Mainline code: Hangman game

secret_word = input("Enter the secret word: ").lower()

# Create the closure function
hangman_game = make_hangman(secret_word)

game_finished = False

while not game_finished:
    guess = input("Guess a letter: ").lower()

    # Optional: only use the first character if user types more than one letter
    guess = guess[0]

    game_finished = hangman_game(guess)

print("You guessed the full word!")
