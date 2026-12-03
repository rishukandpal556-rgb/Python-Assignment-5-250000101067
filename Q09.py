word = input("Word to find: ")
with open("sample.txt", "r", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        if word in line:
            print(f"Line {number}: {line}", end="")
