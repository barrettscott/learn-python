prices = [4.50, 12.00, 30.25, 11.25]
price = float(input("Price: "))
prices.append(price)
for price in prices:
    print(f"${price:.2f}")
total = sum(prices)
print(f"Total: ${total:.2f}")
