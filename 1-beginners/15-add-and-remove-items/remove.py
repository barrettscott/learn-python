prices = [4.50, 12.00, 30.25, 4.50]
if 5.00 in prices:
    prices.remove(5.00)
else:
    print("That's not in the list.")
second = prices.pop(1)
print(second)
print(prices)
