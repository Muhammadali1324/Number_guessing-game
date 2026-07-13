import random


def get_valid_guess():
    while True:
        guess = input("Enter your guess: ").strip()
        try:
            return int(guess)
        except ValueError:
            print(f"Invalid input: '{guess}'. Please enter a whole number.\n")


def play_game(lower=1, upper=100):
    secret_number = random.randint(lower, upper)
    attempts = 0

    print("=== Number Guessing Game ===")
    print(f"I'm thinking of a number between {lower} and {upper}.\n")

    while True:
        guess = get_valid_guess()
        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.\n")
        elif guess > secret_number:
            print("Too high! Try again.\n")
        else:
            print(f"\nCongratulations! You guessed it right: {secret_number}")
            print(f"It took you {attempts} attempt(s).")
            break


def main():
    while True:
        play_game()

        again = input("\nPlay again? (y/n): ").strip().lower()
        print()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()