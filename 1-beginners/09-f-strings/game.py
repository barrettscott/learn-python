import random

print("Welcome to the Guessing Game!")
print("I'm thinking of a number from 1 to 100.")
print("Can you guess it?")
secret = random.randint(1, 100)
for count in range(1, 8):
    guess = int(input(f"Guess {count} of 7: "))
    if guess == secret:
        print(f"You got it in {count} guesses!")
        break
    elif guess > secret:
        print("Too high!")
    else:
        print("Too low!")
if guess != secret:
    print(f"Out of guesses! It was {secret}.")
