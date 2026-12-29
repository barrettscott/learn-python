# Video 28: Sort a List

To copy the code, click a file, then click the copy button at the top right of the code.

- [tracker_start.py](tracker_start.py): the code at the start of the video
- [tracker.py](tracker.py): the code at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `top_scores.py` that prints the top 3 scores from a list, highest first.

## How the solution works

```python
scores = [72, 95, 88, 61, 90]
top = sorted(scores, reverse=True)[:3]
for score in top:
    print(score)
```

- `sorted` with `reverse=True` puts the highest first.
- `[:3]` takes the first three, the same way that it does with a string.
- The loop prints them one at a time: 95, 90, 88.
