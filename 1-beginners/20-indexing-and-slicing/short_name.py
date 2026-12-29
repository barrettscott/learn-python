def short_name(item):
    if len(item) > 15:
        return item[:12] + "..."
    return item

print(short_name("Birthday present for Mom"))
print(short_name("Coffee"))
