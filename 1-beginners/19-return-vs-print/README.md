# Video 19: Return vs. Print

To copy the code, click a file, then click the copy button at the top right of the code.

- [tracker_start.py](tracker_start.py): the code at the start of the video
- [tracker.py](tracker.py): the code at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `area.py` with a function that returns the area of a room. Use it to add up two rooms: 10 by 12, and 8 by 9.

## How the solution works

```python
def get_area(length, width):
    return length * width

total = get_area(10, 12) + get_area(8, 9)
print(total)
```

- `return` hands the area back to the line that called the function.
- That means you can add the two calls together: 120 + 72 is 192.
- If the function printed the area, both calls would give you `None`, and Python can not add those.
