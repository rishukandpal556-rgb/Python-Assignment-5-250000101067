word = input("Word to count: ")
with open("sample.txt", "r", encoding="utf-8") as file:
    words = file.read().split()
print("Occurrences:", sum(item.casefold() == word.casefold() for item in words))
