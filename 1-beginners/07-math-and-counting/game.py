import random

print("Welcome to the Guessing Game!")
print("I'm thinking of a number from 1 to 100.")
print("Can you guess it?")
secret = random.randint(1, 100)
guess = int(input("Your guess: "))
count = 1
while guess != secret:
    if guess > secret:
        print("Too high!")
    else:
        print("Too low!")
    guess = int(input("Your guess: "))
    count += 1
print("Correct!")
print("Guesses:", count)
