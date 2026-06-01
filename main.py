import random

#Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

max_attempts = 10

print("=== Welcome to the Number Guessing Game! ===")
print(f"I'm thinking of a number between 1 and 100. \nYou have {max_attempts} attempts to guess it.")
attempts = 0

while attempts < max_attempts:
    try:
        guess = int(input(f"Attempt {attempts + 1}: Enter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f"Congratulations! You've guessed the number {secret_number} in {attempts} attempts!")
            break
    except ValueError:
        print("Invalid input. Please enter a number.")