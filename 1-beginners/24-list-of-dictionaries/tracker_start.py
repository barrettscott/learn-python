def show_money(label, amount):
    print(f"{label}: ${amount:.2f}")

def to_price(text):
    try:
        return float(text)
    except ValueError:
        return 0

prices = [4.50, 12.00, 30.25, 11.25]
price = to_price(input("Price: "))
while price <= 0:
    print("Type a price above 0, like 4.50.")
    price = to_price(input("Price: "))
prices.append(price)
for price in prices:
    show_money("Price", price)
total = sum(prices)
show_money("Total", total)
show_money("Average", total / len(prices))
