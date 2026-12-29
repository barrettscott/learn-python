# Video 18: Functions

To copy the code, click a file, then click the copy button at the top right of the code.

- [tracker_start.py](tracker_start.py): the code at the start of the video
- [tracker.py](tracker.py): the code at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `hello.py` with a function that takes a name and says hello. Call it for two different people.

## How the solution works

```python
def say_hello(name):
    print(f"Hello, {name}!")

say_hello("Maria")
say_hello("James")
```

- `def` makes the function, but it does not run it.
- `name` is the parameter. It holds whatever you pass in.
- Each call runs the function once, so you get two lines.
