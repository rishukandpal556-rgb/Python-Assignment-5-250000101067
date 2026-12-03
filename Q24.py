path = "r_plus_demo.txt"
with open(path, "w", encoding="utf-8") as file:
    file.write("Original text.\n")
with open(path, "r+", encoding="utf-8") as file:
    original = file.read()
    file.seek(0)
    file.write("Updated")
print("Before update:", original, end="")
