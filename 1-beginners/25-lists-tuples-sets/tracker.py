categories = ("food", "car", "fun", "other")

def get_category():
    category = input("Category (food, car, fun, other): ").strip().lower()
    if category in categories:
        return category
    return "other"

print(get_category())

expenses = [
    {"item": "Coffee", "price": 4.50, "category": "food"},
    {"item": "Movie", "price": 12.00, "category": "fun"},
    {"item": "Gas", "price": 30.25, "category": "car"},
    {"item": "Lunch", "price": 11.25, "category": "food"},
]

for expense in expenses:
    print(f"{expense['item']}: ${expense['price']:.2f}")

totals = {}
for expense in expenses:
    category = expense["category"]
    totals[category] = totals.get(category, 0) + expense["price"]

for category, total in totals.items():
    print(f"{category}: ${total:.2f}")
