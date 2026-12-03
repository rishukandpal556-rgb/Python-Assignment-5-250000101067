with open("sample.txt", "r", encoding="utf-8") as file:
    words = file.read().split()
if words:
    print("Longest word:", max(words, key=len))
else:
    print("The file has no words.")
