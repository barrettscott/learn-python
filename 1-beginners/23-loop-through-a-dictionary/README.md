# Video 23: Loop Through a Dictionary

To copy the code, click a file, then click the copy button at the top right of the code.

You start this video with a new file called `counts.py`.

- [counts.py](counts.py): the code at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `votes.py` that counts the votes in a list, and prints how many each one got.

## How the solution works

```python
votes = ["pizza", "tacos", "pizza", "sushi", "pizza", "tacos"]

counts = {}
for vote in votes:
    counts[vote] = counts.get(vote, 0) + 1

for food, count in counts.items():
    print(f"{food}: {count}")
```

- `counts` starts out empty.
- `counts.get(vote, 0)` gives you the count so far, or 0 if that food is not in there yet.
- `items()` gives you the key and the value together, so the loop needs two variables.
