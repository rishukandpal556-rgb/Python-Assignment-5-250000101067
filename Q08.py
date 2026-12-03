with open("sample.txt", "r", encoding="utf-8") as file:
    word_count = len(file.read().split())
print("Words:", word_count)
