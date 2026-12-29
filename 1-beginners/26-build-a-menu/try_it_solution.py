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

def view_expenses(expenses):
    for expense in expenses:
        print(f"{expense['item']}: ${expense['price']:.2f}")

def show_totals(expenses):
    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["price"]

    for category, total in totals.items():
        print(f"{category}: ${total:.2f}")

expenses = []
while True:
    print("1 Add, 2 View, 3 Totals, 4 Count, 5 Quit")
    choice = input("Choose: ")
    if choice == "1":
        add_expense(expenses)
    elif choice == "2":
        view_expenses(expenses)
    elif choice == "3":
        show_totals(expenses)
    elif choice == "4":
        print(len(expenses))
    elif choice == "5":
        break
    else:
        print("Pick 1, 2, 3, 4, or 5.")
