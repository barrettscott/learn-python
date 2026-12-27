def short_name(item):
    if len(item) > 12:
        return item[:12] + "..."
    return item

print(short_name("Coffee"))
print(short_name("Birthday present for Mom"))
