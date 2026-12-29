# Video 24: A List of Dictionaries

To copy the code, click a file, then click the copy button at the top right of the code.

- [tracker_start.py](tracker_start.py): the code at the start of the video
- [tracker.py](tracker.py): the code at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Start with the expenses from the video. Print only the food expenses, and then the total for food.

## How the solution works

```python
expenses = [
    {"item": "Coffee", "price": 4.50, "category": "food"},
    {"item": "Movie", "price": 12.00, "category": "fun"},
    {"item": "Gas", "price": 30.25, "category": "car"},
    {"item": "Lunch", "price": 11.25, "category": "food"},
]

total = 0
for expense in expenses:
    if expense["category"] == "food":
        print(expense["item"])
        total += expense["price"]
print(f"Food: ${total:.2f}")
```

- Each time through the loop, `expense` is one dictionary.
- The `if` checks its category, so only food gets printed and added.
- The last `print` is not indented, so it runs once, after the loop.
