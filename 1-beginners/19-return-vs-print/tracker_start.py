def show_money(label, amount):
    print(f"{label}: ${amount:.2f}")

prices = [4.50, 12.00, 30.25, 11.25]
price = float(input("Price: "))
prices.append(price)
for price in prices:
    show_money("Price", price)
total = sum(prices)
show_money("Total", total)
show_money("Average", total / len(prices))
