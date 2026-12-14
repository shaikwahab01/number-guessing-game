"""
Contributed by John Doe
A personalized version of the number guessing game.
"""
import random

def main():
    print("Hello! I'm Danae's version of the game.")
    print("I'm thinking of a number between 1 and 50.")  # different range
    number = random.randint(1, 50)
    attempts = 0

    while True:
        try:
            guess = int(input("Your guess: "))
            attempts += 1
            if guess < number:
                print("Too low!")
            elif guess > number:
                print("Too high!")
            else:
                print(f"Woot Woot! You got it in {attempts} tries.")
                break
        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    main()
