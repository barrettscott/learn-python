# Video 15: Lists

To copy the code, click a file, then click the copy button at the top right of the code.

You start this video with an empty file.

- [tracker.py](tracker.py): the code at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `movies.py` with a list of three movies. Print the first one, the last one, and how many there are.

## How the solution works

```python
movies = ["Jaws", "Rocky", "Alien"]
print(movies[0])
print(movies[-1])
print(len(movies))
```

- The first item is at index 0, not 1.
- Index -1 is always the last item, no matter how long the list is.
- `len` counts the items, so it prints 3.
