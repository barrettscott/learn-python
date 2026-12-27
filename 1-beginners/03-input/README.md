# Video 3: Python input()

To copy the code, click a file, then click the copy button at the top right of the code.

- [game_start.py](game_start.py): the game at the start of the video
- [game.py](game.py): the game at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `age.py` that asks for your age, then prints how old you'll be a year from now.

## How the solution works

```python
age = int(input("How old are you? "))
print(age + 1)
```

- `input` asks the question and gives you back what the person typed, as text.
- `int` turns that text into a number, so you can add to it.
- `age + 1` is how old you'll be a year from now. If you type 30, it prints 31.
