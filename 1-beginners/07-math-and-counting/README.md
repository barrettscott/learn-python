# Video 7: Math and Counting

To copy the code, click a file, then click the copy button at the top right of the code.

- [game_start.py](game_start.py): the game at the start of the video
- [game.py](game.py): the game at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `room.py` that asks for the length and width of a room, and prints the area.

## How the solution works

```python
length = int(input("Length: "))
width = int(input("Width: "))
area = length * width
print("Area:", area)
```

- Both inputs need `int`, because `input` always gives you text.
- The area of a rectangle is the length times the width, and `*` means multiply.
- The comma in `print` lets you print text and a number together.
