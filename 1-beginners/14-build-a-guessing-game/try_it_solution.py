import random

def to_number(text):
    try:
        return int(text)
    except ValueError:
        return 0

def get_guess(count):
    guess = to_number(input(f"Guess {count} of 7: "))
    while guess < 1 or guess > 100:
        print("Type a whole number from 1 to 100.")
        guess = to_number(input(f"Guess {count} of 7: "))
    return guess

def show_hint(guess, secret):
    if guess > secret:
        print("Too high!")
    else:
        print("Too low!")

def play_game():
    print("Welcome to the Guessing Game!")
    print("I'm thinking of a number from 1 to 100.")
    print("Can you guess it?")
    secret = random.randint(1, 100)
    for count in range(1, 8):
        guess = get_guess(count)
        if guess == secret:
            print(f"You got it in {count} guesses!")
            break
        show_hint(guess, secret)
    if guess != secret:
        print(f"Out of guesses! It was {secret}.")

again = "yes"
while again == "yes":
    play_game()
    again = input("Play again? ")
print("Thanks for playing!")
