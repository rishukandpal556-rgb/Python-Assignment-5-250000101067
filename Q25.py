with open("w_plus_demo.txt", "w+", encoding="utf-8") as file:
    file.write("Written and then read.")
    file.seek(0)
    print(file.read())
