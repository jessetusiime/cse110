"""
Author: TUSIIME JESSE
Description: Number Guessing Game

"""
import random
keep_playing = "yes"

while keep_playing == "yes":
    secret_number = random.randint(1, 100)

    guess_count = 0
    guess= -1

    while guess != 42:
        guess= int(input("What is your guess? "))
        guess_count = guess_count + 1

        if guess < secret_number:
            print("higher")
        elif guess > secret_number:
            print("lower")
        else:
            print("You guessed it!")

    print(f"It took you {guess_count} guesses")

    keep_playing = input("Would you like to play again (yes/no)? ")