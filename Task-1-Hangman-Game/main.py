import random

# Predefined words
WORDS = [
    "python",
    "computer",
    "developer",
    "programming",
    "keyboard"
]

MAX_ATTEMPTS = 6


def display_word(word, guessed_letters):
    """Display guessed letters and hide remaining letters."""
    return " ".join(
        letter if letter in guessed_letters else "_"
        for letter in word
    )


def get_valid_guess(guessed_letters):
    """Accept and validate one alphabet letter."""

    while True:
        guess = input("Enter a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input! Enter exactly one letter.")
            continue

        if guess in guessed_letters:
            print("You have already guessed this letter.")
            continue

        return guess


def play_game():
    """Run one round of Hangman."""

    word = random.choice(WORDS)
    guessed_letters = set()
    incorrect_attempts = 0

    print("\n================================")
    print("       WELCOME TO HANGMAN")
    print("================================")
    print(f"You have {MAX_ATTEMPTS} incorrect attempts.")
    print("Guess the hidden word!\n")

    while incorrect_attempts < MAX_ATTEMPTS:

        print("Word:", display_word(word, guessed_letters))
        print(
            f"Incorrect attempts: "
            f"{incorrect_attempts}/{MAX_ATTEMPTS}"
        )

        guess = get_valid_guess(guessed_letters)
        guessed_letters.add(guess)

        if guess in word:
            print("Correct guess!\n")

            if all(letter in guessed_letters for letter in word):
                print("Congratulations! You won!")
                print(f"The correct word was: {word}")
                return

        else:
            incorrect_attempts += 1
            print("Wrong guess!\n")

    print("GAME OVER!")
    print(f"The correct word was: {word}")


def main():
    """Main program with replay functionality."""

    while True:
        play_game()

        choice = input(
            "\nWould you like to play again? (yes/no): "
        ).strip().lower()

        if choice not in ("yes", "y"):
            print("\nThank you for playing Hangman!")
            break


if __name__ == "__main__":
    main()