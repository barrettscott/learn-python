# Video 18: Add Up a List

To copy the code, click a file, then click the copy button at the top right of the code.

- [tracker_start.py](tracker_start.py): the code at the start of the video
- [tracker.py](tracker.py): the code at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `scores.py` that adds up a list of scores with a loop. Then check it with `sum`.

## How the solution works

```python
scores = [90, 85, 72]
total = 0
for score in scores:
    total += score
print(total)
print(sum(scores))
```

- `total` starts at 0 above the loop. If it was inside, it would go back to 0 every time.
- Each time through the loop, it adds one score.
- `sum` does the same thing in one step, so both lines print 247.
