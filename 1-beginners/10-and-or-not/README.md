# Video 10: And, Or, and Not

To copy the code, click a file, then click the copy button at the top right of the code.

- [game_start.py](game_start.py): the game at the start of the video
- [game.py](game.py): the game at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `ticket.py`. A ticket is $8 if you are under 12, or if you are 65 or older. For everyone else, it is $15.

## How the solution works

```python
age = int(input("Age: "))
if age < 12 or age >= 65:
    print("Your ticket is $8.")
else:
    print("Your ticket is $15.")
```

- It has to be `or`, because nobody is under 12 and 65 or older at the same time.
- You need the variable on both sides: `age < 12 or age >= 65`.
- `>=` means greater than or equal to, so someone who is exactly 65 gets the lower price.
