# Video 14: Build a Guessing Game

To copy the code, click a file, then click the copy button at the top right of the code.

You start this video with an empty file.

- [game.py](game.py): the game at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Ask the player if they want to play again.

## How the solution works

```python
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
```

- The whole game moves into a function called `play_game`, so everything in it is indented.
- `again` starts as yes, so the loop runs the first time.
- After each game, it asks again. If you type anything other than yes, the loop ends.
- You get a new secret number every game, because `random.randint` is inside of the function.
