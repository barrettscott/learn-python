# Video 13: How to Read Python Errors

To copy the code, click a file, then click the copy button at the top right of the code.

- [game_start.py](game_start.py): the game at the start of the video
- [game.py](game.py): the game at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** This program has three mistakes. Fix them one at a time, using what the error tells you.

## How the solution works

```python
age = int(input("Age: "))
if age >= 18:
    print("You can vote.")
else:
    print(f"You can vote in {18 - age} years.")
```

- First, a `SyntaxError: expected ':'`. The `if` line needs a colon at the end.
- Then a `TypeError`. `input` gives you text, so it needs `int` before you can compare it to 18.
- Then, when you type an age under 18, a `NameError`. The variable is `age`, not `Age`.
- Python only shows you one error at a time, so run it again after every fix.
