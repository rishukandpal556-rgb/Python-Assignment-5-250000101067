word = input("Word to search: ")
with open("sample.txt", "r", encoding="utf-8") as file:
    exists = word.casefold() in file.read().casefold().split()
print("Word exists." if exists else "Word not found.")
