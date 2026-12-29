# Video 15: Add and Remove Items in a List

To copy the code, click a file, then click the copy button at the top right of the code.

- [tracker_start.py](tracker_start.py): the code at the start of the video
- [tracker.py](tracker.py): the code at the end of the video
- [remove.py](remove.py): `in`, `remove`, and `pop`, from the practice file
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `shopping.py`. Start with milk and eggs, add bread, remove milk, and print the list.

## How the solution works

```python
shopping = ["milk", "eggs"]
shopping.append("bread")
shopping.remove("milk")
print(shopping)
```

- `append` puts bread at the end.
- `remove` looks for the value, so you give it `"milk"` and not an index.
- Neither one gives you a new list. They change the list that you have, so there is no equal sign.
