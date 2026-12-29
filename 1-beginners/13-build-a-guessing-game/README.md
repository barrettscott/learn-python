# Video 13: Build a Guessing Game

To copy the code, click a file, then click the copy button at the top right of the code.

You start this video with an empty file.

- [game.py](game.py): the game at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Ask the player if they want to play again.

## How the solution works

```python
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
```

- The whole game goes inside of a `while` loop, so everything in it is indented one more time.
- `again` starts as yes, so the loop runs the first time.
- After each game, it asks again. If you type anything other than yes, the loop ends.
- You get a new secret number every game, because `random.randint` is inside of the loop.
