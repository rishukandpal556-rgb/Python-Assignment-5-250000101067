from pathlib import Path
source = Path("rename_source_q49.txt")
destination = Path("renamed_q49.txt")
if not source.exists():
    source.write_text("This is the Q49 demo text file.\n", encoding="utf-8")
if destination.exists():
    raise FileExistsError(f"Refusing to overwrite {destination}")
source.rename(destination)
print(destination.read_text(encoding="utf-8"))
