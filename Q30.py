file = open("sample.txt", "r", encoding="utf-8")
print(file.read())
file.close()
print("Is file closed?", file.closed)
