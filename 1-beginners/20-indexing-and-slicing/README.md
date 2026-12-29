# Video 20: String Indexing and Slicing

To copy the code, click a file, then click the copy button at the top right of the code.

You start this video with a new file called `short_name.py`.

- [short_name.py](short_name.py): the code at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `phone.py`. From the phone number 303-555-0142, print the area code and the last 4 digits.

## How the solution works

```python
phone = "303-555-0142"
print(phone[:3])
print(phone[-4:])
```

- `phone[:3]` starts at the beginning and stops before index 3, so you get 303.
- `phone[-4:]` starts 4 from the end and goes to the end, so you get 0142.
