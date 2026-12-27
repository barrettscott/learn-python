categories = ("food", "car", "fun", "other")

def get_category():
    category = input("Category: ").strip().lower()
    if category in categories:
        return category
    return "other"

print(get_category())
