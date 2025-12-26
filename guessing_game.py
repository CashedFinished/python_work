# The Guessing Game
# A game to test the methods of the 'Random'- Module

import random
from symbol import pass_stmt

lowest_number = 1
highest_number = 10

answer = random.randint(lowest_number, highest_number)

guesses = 0
is_running = True

print("\n-----Python number guessing game------\n")

print(f"Select a number between {lowest_number} & {highest_number}")

while is_running:

    guess = (input("\nEnter your guess: "))

    if guess.isdigit():
        guess = int(guess)
        guesses += 1
        if guess < lowest_number or guess > highest_number:
            print("That number is out of range")
            print(f"Please select a number between {lowest_number} & {highest_number}")
        elif guess > answer:
            print(f"That number is too high, select again.")
        elif guess < answer:
            print(f"That number is too low, select again.")
        else:
            print(f"That's CORRECT ! How'd you do it in only {guesses} attempts.")
            is_running = False

    else:
        print("Invalid Guess")


