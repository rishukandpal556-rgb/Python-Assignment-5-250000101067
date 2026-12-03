with open("sample.txt", "r", encoding="utf-8") as source:
    text = source.read()
with open("reverse_characters.txt", "w", encoding="utf-8") as destination:
    destination.write(text[::-1])
