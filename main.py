import random

max_guesses = 7

print("\nI'm thinking of a number from 1 to 100")
print(f"You have {max_guesses} guesses")

while True:
    secret_number = random.randint(1, 100)
    attempt = 1

    while attempt <= max_guesses:
        try:
            guess = int(input(f"\nEnter guess {attempt} of {max_guesses}: "))
        except ValueError:
            print("Enter a valid number")
            continue

        if not (1 <= guess <= 100):
            print("Please enter a number between 1 and 100")
            continue

        if guess == secret_number:
            word = "guess" if attempt == 1 else "guesses"
            print(f"Way to Go You Guessed The Number in {attempt} {word}.")
            break
        elif guess > secret_number:
            print("Too High")
        else:
            print("Too Low")
        attempt += 1
    else:
        print(f"Out of Guesses! The number was {secret_number}")

    play_again = input("\nDo you want to play again? (y/n): ").strip().lower()
    if play_again not in ("y", "yes"):
        print("Thanks for playing!")
        break












