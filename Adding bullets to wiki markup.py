def wiki_bullets(items, level=1):
    for item in items:
        if isinstance(item, list):
            wiki_bullets(item, level + 1)
        else:
            print("*" * level, item)

# Example usage
content = [
    "Fruits",
    ["Apple", "Banana"],
    "Vegetables",
    ["Carrot", "Spinach"]
]

wiki_bullets(content)
