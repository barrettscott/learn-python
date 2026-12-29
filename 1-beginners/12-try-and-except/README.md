# Video 12: Try and Except

To copy the code, click a file, then click the copy button at the top right of the code.

- [game_start.py](game_start.py): the game at the start of the video
- [game.py](game.py): the game at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `birthday.py` that asks for an age, and prints how old you will be next year. If the person types a word, tell them to type a number.

## How the solution works

```python
try:
    age = int(input("Age: "))
    print(f"Next year, you'll be {age + 1}.")
except ValueError:
    print("Type a number, like 30.")
```

- `int` can't turn a word into a number, so that line goes inside of `try`.
- The `print` line goes in there too, because there is no age to print if `int` fails.
- `except ValueError` only catches that one error, so a mistake in your code still shows up.
