extra_text = input("Text to append: ")
with open("sample.txt", "a", encoding="utf-8") as file:
    file.write(extra_text + "\n")
