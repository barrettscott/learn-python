# Video 25: Lists vs. Tuples vs. Sets

To copy the code, click a file, then click the copy button at the top right of the code.

- [tracker_start.py](tracker_start.py): the code at the start of the video
- [tracker.py](tracker.py): the code at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `guests.py`. Some people signed up twice. Print how many different people are coming, and whether Maria is one of them.

## How the solution works

```python
names = ["Maria", "James", "Maria", "Ana", "James"]
guests = set(names)
print(len(guests))
print("Maria" in guests)
```

- `set(names)` keeps one of each name, so the duplicates are gone.
- `len` works on a set too, and it prints 3.
- `in` gives you True or False.
