categories = ["food", "fun", "car", "food"]

counts = {}
for category in categories:
    counts[category] = counts.get(category, 0) + 1

for category, count in counts.items():
    print(f"{category}: {count}")
