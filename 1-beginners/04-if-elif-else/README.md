# Video 4: If, Elif, and Else

To copy the code, click a file, then click the copy button at the top right of the code.

- [game_start.py](game_start.py): the game at the start of the video
- [game.py](game.py): the game at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `temperature.py` that asks for the temperature, then says if it's hot, cold, or nice out.

## How the solution works

```python
temp = int(input("Temperature: "))
if temp > 80:
    print("It is hot.")
elif temp < 50:
    print("It is cold.")
else:
    print("It is nice out.")
```

- `int(input(...))` gets the temperature as a number, so you can compare it.
- Python checks `temp > 80` first. If that's true, it prints that it's hot and skips the rest.
- If it isn't, Python checks `temp < 50`.
- If neither one is true, `else` runs, and it's nice out.
