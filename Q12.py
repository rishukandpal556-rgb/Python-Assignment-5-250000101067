names = ["Aarav", "Diya", "Kabir", "Meera", "Rohan"]
with open("students.txt", "w", encoding="utf-8") as file:
    for name in names:
        file.write(name + "\n")
