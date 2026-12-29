prices = [4.50, 12.00, 30.25, 11.25]
price = float(input("Price: "))
prices.append(price)
for price in prices:
    print(f"${price:.2f}")

big = 0
for price in prices:
    if price > 10:
        big += 1
print(f"{big} over $10")
