from pathlib import Path
path = Path("assignment5_temp_q50.txt")
try:
    with path.open("w", encoding="utf-8") as file:
        file.write("Temporary file handling demo.\n")
    with path.open("r", encoding="utf-8") as file:
        print(file.read(), end="")
finally:
    if path.exists():
        path.unlink()
        print("Temporary demo file deleted.")
