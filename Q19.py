number = int(input("Table number: "))
with open("multiplication_table.txt", "w", encoding="utf-8") as file:
    for i in range(1, 11):
        file.write(f"{number} x {i} = {number * i}\n")
