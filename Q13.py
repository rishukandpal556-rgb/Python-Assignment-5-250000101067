lines = ["First line\n", "Second line\n", "Third line\n"]
with open("lines.txt", "w", encoding="utf-8") as file:
    file.writelines(lines)
