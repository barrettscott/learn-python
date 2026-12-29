item = input("Item: ").strip()
price = float(input("Price: ").replace("$", ""))
category = input("Category: ").strip().lower()

print(item)
print(f"${price:.2f}")
print(category)
