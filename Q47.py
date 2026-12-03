from pathlib import Path
path = Path(input("Path to check: "))
print("File" if path.is_file() else "Directory" if path.is_dir() else "Neither a file nor a directory")
