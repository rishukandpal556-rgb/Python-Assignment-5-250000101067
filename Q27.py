with open("sample.txt", "r", encoding="utf-8") as file:
    print("Initial position:", file.tell())
    file.read(5)
    print("After reading 5 characters:", file.tell())
