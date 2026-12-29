item = input("Item: ").strip()
price = float(input("Price: ").replace("$", ""))
category = input("Category: ").strip().lower()

expense = {"item": item, "price": price, "category": category}
print(expense["item"])
print(f"${expense['price']:.2f}")
print(expense["category"])
