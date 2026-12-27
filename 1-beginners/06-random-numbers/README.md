# Video 6: Random Numbers

To copy the code, click a file, then click the copy button at the top right of the code.

- [game_start.py](game_start.py): the game at the start of the video
- [game.py](game.py): the game at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `dice.py` that rolls two dice and prints each one and the total.

## How the solution works

```python
import random

die1 = random.randint(1, 6)
die2 = random.randint(1, 6)
print(die1)
print(die2)
print(die1 + die2)
```

- `import random` goes at the top, because Python needs it before you can use `randint`.
- `random.randint(1, 6)` gives you a whole number from 1 to 6, and both 1 and 6 can come up.
- You need two separate calls. One call gives you one roll.
- `die1 + die2` adds them, because they are numbers and not strings.
