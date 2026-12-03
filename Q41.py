from pathlib import Path
path = Path(input("Path to check: "))
print("File exists." if path.is_file() else "File does not exist.")
