with open("sample.txt", "r", encoding="utf-8") as file:
    character_count = len(file.read())
print("Characters:", character_count)
