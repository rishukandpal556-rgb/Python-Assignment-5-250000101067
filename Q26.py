path = "a_plus_demo.txt"
with open(path, "a+", encoding="utf-8") as file:
    file.write("Appended text.\n")
    file.seek(0)
    print(file.read())
