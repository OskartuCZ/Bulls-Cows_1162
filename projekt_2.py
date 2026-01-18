"""
projekt_2.py: druhý projekt do Engeto Online Python Akademie

author: Oskar Tuž
email: 1162@student.itgymnazium.cz
"""

import random


def greeting():
    print("Hi there!")
    print("-" * 50)
    print("I've generated a random 4 digit number for you.")
    print("Let's play a bulls and cows game.")
    print("-" * 50)


def generate_number():
    numbers = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]

    first = random.choice(numbers[1:])
    numbers.remove(first)

    second = random.choice(numbers)
    numbers.remove(second)

    third = random.choice(numbers)
    numbers.remove(third)

    fourth = random.choice(numbers)

    return first + second + third + fourth


def guess_format(guess):
    if len(guess) != 4:
        print("Please enter exactly 4 digits.")
        return False

    if not guess.isdigit():
        print("Please enter only digits (no letters or spaces).")
        return False

    if guess[0] == "0":
        print("The number must not start with 0.")
        return False

    if len(set(guess)) != 4:
        print("Digits must not repeat.")
        return False

    return True


def count_bulls_cows(secret, guess):
    bulls = 0
    cows = 0

    for i in range(4):
        if secret[i] == guess[i]:
            bulls += 1

    for digit in guess:
        if digit in secret:
            cows += 1

    cows = cows - bulls
    return bulls, cows


def game():
    greeting()
    secret = generate_number()
    attempts = 0

    while True:
        guess = input("Enter a number: ").strip()

        if not guess_format(guess):
            print("-" * 50)
            continue

        attempts += 1
        bulls, cows = count_bulls_cows(secret, guess)

        bull_text = "bull" if bulls == 1 else "bulls"
        cow_text = "cow" if cows == 1 else "cows"

        print(f"{bulls} {bull_text}, {cows} {cow_text}")
        print("-" * 50)

        if bulls == 4:
            print(f"Correct, you've guessed the right number in {attempts} guesses!")
            print("-" * 50)
            print("That's amazing!")
            break


game()
