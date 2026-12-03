with open("natural_numbers.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(str(n) for n in range(1, 101)) + "\n")
