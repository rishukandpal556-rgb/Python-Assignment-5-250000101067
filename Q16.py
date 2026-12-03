demo = "write_append_demo.txt"
with open(demo, "w", encoding="utf-8") as file:
    file.write("This replaces the old contents.\n")
with open(demo, "a", encoding="utf-8") as file:
    file.write("This is appended at the end.\n")
with open(demo, "r", encoding="utf-8") as file:
    print(file.read())
