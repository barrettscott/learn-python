import json

high_score = 4
with open("high_score.json", "w") as file:
    json.dump(high_score, file)

with open("high_score.json") as file:
    saved = json.load(file)
print(saved)
