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
