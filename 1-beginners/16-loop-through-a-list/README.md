# Video 16: Loop Through a List

To copy the code, click a file, then click the copy button at the top right of the code.

- [tracker_start.py](tracker_start.py): the code at the start of the video
- [tracker.py](tracker.py): the code at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `evens.py` that counts how many numbers in a list are even.

## How the solution works

```python
numbers = [4, 7, 10, 3, 8]
evens = 0
for number in numbers:
    if number % 2 == 0:
        evens += 1
print(evens)
```

- `%` gives you what is left over after you divide. A number is even if there is nothing left over when you divide it by 2, so `number % 2` is 0.
- `evens` starts at 0, before the loop.
- It only goes up when the number is even, so 4, 10, and 8 give you 3.
