# Video 2: Python Variables

To copy the code, click a file, then click the copy button at the top right of the code.

- [game_start.py](game_start.py): the game at the start of the video
- [game.py](game.py): the game at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a variable called `max_guesses` and set it to 7. Print it, change it to 5, and print it again.

## How the solution works

```python
print("Welcome to the Guessing Game!")
print("I'm thinking of a number from 1 to 100.")
print("Can you guess it?")
secret = 37
max_guesses = 7
print(max_guesses)
max_guesses = 5
print(max_guesses)
```

- `max_guesses = 7` stores 7 in the variable, and `print(max_guesses)` prints it.
- `max_guesses = 5` replaces the 7, so the same `print` line now prints 5.
- There are no quotes around `max_guesses` in the `print` lines. With quotes, you'd get the word instead of the number.
