position = int(input("Character position to start reading from: "))
with open("sample.txt", "r", encoding="utf-8") as file:
    file.seek(position)
    print(file.read())
