# Rock Paper Scissors Game
# The user plays against the computer over multiple rounds

import random

def get_computer_choice():
    """Randomly select the computer's choice."""
    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)

def determine_winner(user_choice, computer_choice):
    """Determine the winner based on game rules."""
    if user_choice == computer_choice:
        return "It's a tie!"
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "scissors" and computer_choice == "paper") or \
         (user_choice == "paper" and computer_choice == "rock"):
        return "You win!"
    else:
        return "Computer wins!"

def play_game():
    """Main game loop."""
    print("=" * 35)
    print("   Welcome to Rock Paper Scissors!")
    print("=" * 35)

    user_wins = 0
    computer_wins = 0
    ties = 0

    while True:
        print("\nOptions: rock | paper | scissors")
        user_choice = input("Enter your choice: ").strip().lower()

        # Validate user input
        if user_choice not in ["rock", "paper", "scissors"]:
            print("Invalid choice! Please enter rock, paper, or scissors.")
            continue

        computer_choice = get_computer_choice()
        print(f"Computer chose: {computer_choice}")

        result = determine_winner(user_choice, computer_choice)
        print(result)

        # Update score
        if result == "You win!":
            user_wins += 1
        elif result == "Computer wins!":
            computer_wins += 1
        else:
            ties += 1

        # Show current score
        print(f"\nScore -> You: {user_wins} | Computer: {computer_wins} | Ties: {ties}")

        # Ask to play again
        play_again = input("\nPlay another round? (yes/no): ").strip().lower()
        if play_again != "yes":
            print("\nThanks for playing! Final score:")
            print(f"  You: {user_wins} | Computer: {computer_wins} | Ties: {ties}")
            break

# Run the game
play_game()
