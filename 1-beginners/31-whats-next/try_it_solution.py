import json

categories = ("food", "car", "fun", "other")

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

def to_number(text):
    try:
        return int(text)
    except ValueError:
        return 0

def delete_expense(expenses):
    number = 1
    for expense in expenses:
        print(f"{number} {expense['item']}")
        number += 1
    choice = to_number(input("Delete which one? "))
    if choice >= 1 and choice <= len(expenses):
        expenses.pop(choice - 1)
    else:
        print("That number isn't on the list.")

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
    print("1 Add, 2 View, 3 Totals, 4 Delete, 5 Quit")
    choice = input("Choose: ")
    if choice == "1":
        add_expense(expenses)
        save_expenses(expenses)
    elif choice == "2":
        view_expenses(expenses)
    elif choice == "3":
        show_totals(expenses)
    elif choice == "4":
        delete_expense(expenses)
        save_expenses(expenses)
    elif choice == "5":
        break
    else:
        print("Pick 1, 2, 3, 4, or 5.")
