print("Welcome to the Guessing Game!")
print("I'm thinking of a number from 1 to 100.")
print("Can you guess it?")
secret = 37
guess = int(input("Your guess: "))
if guess > secret:
    print("Too high!")
elif guess < secret:
    print("Too low!")
else:
    print("Correct!")
