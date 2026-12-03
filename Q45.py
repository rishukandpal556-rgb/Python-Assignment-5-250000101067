from pathlib import Path
directory = Path("created_directory_q45")
directory.mkdir(exist_ok=True)
print("Directory created or already exists:", directory.resolve())
