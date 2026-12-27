# Video 8: For Loops and range()

To copy the code, click a file, then click the copy button at the top right of the code.

- [game_start.py](game_start.py): the game at the start of the video
- [game.py](game.py): the game at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `sevens.py` that prints 7 times every number from 1 to 10.

## How the solution works

```python
for number in range(1, 11):
    print(7 * number)
```

- `range(1, 11)` goes from 1 to 10, because it stops before the second number.
- `number` is 1 the first time through, then 2, and so on.
- Each time through the loop, it prints 7 times that number.
