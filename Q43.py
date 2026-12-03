from pathlib import Path
source = Path("rename_source_demo.txt")
destination = Path("renamed_demo.txt")
if not source.exists():
    source.write_text("Demo file for Q43.\n", encoding="utf-8")
if destination.exists():
    raise FileExistsError(f"Refusing to overwrite {destination}")
source.rename(destination)
print(f"Renamed {source} to {destination}")
