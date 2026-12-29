import json

categories = ("food", "car", "fun", "other")

def get_category():
    category = input("Category (food, car, fun, other): ").strip().lower()
    if category in categories:
        return category
    return "other"

def add_expense(expenses):
    item = input("Item: ").strip()
    price = float(input("Price: ").replace("$", ""))
    category = get_category()
    expense = {"item": item, "price": price, "category": category}
    expenses.append(expense)

def price_of(expense):
    return expense["price"]

def view_expenses(expenses):
    biggest = sorted(expenses, key=price_of, reverse=True)
    for expense in biggest:
        print(f"{expense['item']}: ${expense['price']:.2f}")

def show_totals(expenses):
    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["price"]

    for category, total in totals.items():
        print(f"{category}: ${total:.2f}")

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
