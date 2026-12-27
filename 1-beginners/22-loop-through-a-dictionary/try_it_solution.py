votes = ["pizza", "tacos", "pizza", "sushi", "pizza", "tacos"]

counts = {}
for vote in votes:
    counts[vote] = counts.get(vote, 0) + 1

for food, count in counts.items():
    print(f"{food}: {count}")
