# Video 29: Build an Expense Tracker

To copy the code, click a file, then click the copy button at the top right of the code.

You start this video with an empty file.

- [tracker.py](tracker.py): the code at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Add a monthly budget of $100, and show how much is left when you choose Totals.

## How the solution works

```python
import json

categories = ("food", "car", "fun", "other")
budget = 100

def get_category():
    category = input("Category (food, car, fun, other): ").strip().lower()
    if category in categories:
        return category
    return "other"

def to_price(text):
    try:
        return float(text.replace("$", ""))
    except ValueError:
        return 0

def get_price():
    price = to_price(input("Price: "))
    while price <= 0:
        print("Type a price above 0, like 4.50.")
        price = to_price(input("Price: "))
    return price

def add_expense(expenses):
    item = input("Item: ").strip()
    price = get_price()
    category = get_category()
    expense = {"item": item, "price": price, "category": category}
    expenses.append(expense)

def price_of(expense):
    return expense["price"]

def short_name(item):
    if len(item) > 15:
        return item[:12] + "..."
    return item

def view_expenses(expenses):
    biggest = sorted(expenses, key=price_of, reverse=True)
    for expense in biggest:
        print(f"{short_name(expense['item'])}: ${expense['price']:.2f}")

def show_totals(expenses):
    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["price"]

    spent = 0
    for category, total in totals.items():
        print(f"{category}: ${total:.2f}")
        spent += total
    print(f"Left this month: ${budget - spent:.2f}")

def save_expenses(expenses):
    with open("expenses.json", "w") as file:
        json.dump(expenses, file)

def load_expenses():
    try:
        with open("expenses.json") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

expenses = load_expenses()
while True:
    print("1 Add, 2 View, 3 Totals, 4 Quit")
    choice = input("Choose: ")
    if choice == "1":
        add_expense(expenses)
        save_expenses(expenses)
    elif choice == "2":
        view_expenses(expenses)
    elif choice == "3":
        show_totals(expenses)
    elif choice == "4":
        break
    else:
        print("Pick 1, 2, 3, or 4.")
```

- `budget` goes near the top, so it is easy to find and change.
- `spent` starts at 0 before the loop, and each category total gets added to it.
- The last `print` is not indented as far as the loop, so it runs once at the end.
- `budget - spent` is what you have left. If you went over, it is a negative number.
