with open("sample.txt", "r", encoding="utf-8") as file:
    file.seek(5)
    print("Position after seek:", file.tell())
    print("Remaining text:", file.read())
