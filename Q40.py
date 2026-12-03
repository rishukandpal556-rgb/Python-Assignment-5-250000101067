with open("file_one.txt", "r", encoding="utf-8") as first:
    text_one = first.read()
with open("file_two.txt", "r", encoding="utf-8") as second:
    text_two = second.read()
with open("merged.txt", "w", encoding="utf-8") as output:
    output.write(text_one)
    if text_one and not text_one.endswith("\n"):
        output.write("\n")
    output.write(text_two)
