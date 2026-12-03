from pathlib import Path
path = Path("sample.txt")
with path.open("r", encoding="utf-8") as file:
    print(file.read())
