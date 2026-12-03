character = input("Starting character: ")
if len(character) != 1:
    raise ValueError("Enter exactly one character.")
with open("sample.txt", "r", encoding="utf-8") as file:
    for line in file:
        if line.startswith(character):
            print(line, end="")
