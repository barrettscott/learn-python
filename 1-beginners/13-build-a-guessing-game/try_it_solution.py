import random

again = "yes"
while again == "yes":
    print("Welcome to the Guessing Game!")
    print("I'm thinking of a number from 1 to 100.")
    print("Can you guess it?")
    secret = random.randint(1, 100)
    for count in range(1, 8):
        guess = 0
        while guess < 1 or guess > 100:
            try:
                guess = int(input(f"Guess {count} of 7: "))
                if guess < 1 or guess > 100:
                    print("It has to be from 1 to 100.")
            except ValueError:
                print("Type a whole number, like 50.")
        if guess == secret:
            print(f"You got it on guess {count}!")
            break
        elif guess > secret:
            print("Too high!")
        else:
            print("Too low!")
    if guess != secret:
        print(f"Out of guesses! It was {secret}.")
    again = input("Play again? ")
print("Thanks for playing!")
