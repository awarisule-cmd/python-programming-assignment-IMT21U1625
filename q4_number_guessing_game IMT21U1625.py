# Number Guessing Game
# The computer picks a random number between 1 and 100, and the user guesses it

import random

def play_guessing_game():
    """Main game logic for the number guessing game."""
    print("=" * 40)
    print("     Welcome to the Number Guessing Game!")
    print("=" * 40)

    while True:
        # Computer generates a random number
        secret_number = random.randint(1, 100)
        attempts = 0

        print("\nI have picked a number between 1 and 100. Try to guess it!")

        while True:
            try:
                if attempts == 0:
                    guess = int(input("\nGuess a number between 1 and 100: "))
                else:
                    guess = int(input("Guess again: "))
            except ValueError:
                print("Please enter a valid whole number.")
                continue

            attempts += 1

            # Give the user a hint
            if guess < secret_number:
                print("Too low!")
            elif guess > secret_number:
                print("Too high!")
            else:
                print(f"Correct! You guessed the number in {attempts} attempt(s).")
                break

        # Ask to play again
        play_again = input("\nPlay again? (yes/no): ").strip().lower()
        if play_again != "yes":
            print("Thanks for playing!")
            break

# Run the game
play_guessing_game()
