# Video 9: F-Strings

To copy the code, click a file, then click the copy button at the top right of the code.

- [game_start.py](game_start.py): the game at the start of the video
- [game.py](game.py): the game at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `coffee.py` with an item and a price, and print `Coffee costs $4.50`.

## How the solution works

```python
item = "Coffee"
price = 4.5
print(f"{item} costs ${price:.2f}")
```

- The `f` goes right before the opening quote.
- Each variable goes in curly braces, and Python fills in its value.
- The dollar sign is just text, so it goes outside of the braces.
- `:.2f` gives you two decimal places, so 4.5 prints as 4.50.
