from pathlib import Path
path = Path(input("File path: "))
if path.exists():
    print("Name:", path.name)
    print("Suffix:", path.suffix)
    print("Size (bytes):", path.stat().st_size)
    print("Is file:", path.is_file())
    print("Is directory:", path.is_dir())
else:
    print("Path does not exist.")
