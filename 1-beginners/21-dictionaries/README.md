# Video 21: Dictionaries

To copy the code, click a file, then click the copy button at the top right of the code.

- [tracker_start.py](tracker_start.py): the code at the start of the video
- [tracker.py](tracker.py): the code at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `contact.py` with a dictionary for one person: a name, a phone number, and a city. Print the name, change the city, and print the city.

## How the solution works

```python
contact = {"name": "Maria", "phone": "303-555-0142", "city": "Denver"}
print(contact["name"])
contact["city"] = "Boston"
print(contact["city"])
```

- Each key has a colon and then its value, and there is a comma between the pairs.
- You look up a value with its key, in square brackets.
- Storing a value in a key that is already there replaces the old one.
