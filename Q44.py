from pathlib import Path
path = Path("delete_demo_q44.txt")
if not path.exists():
    path.write_text("This demo file is safe to delete.\n", encoding="utf-8")
path.unlink()
print(f"Deleted only the assignment demo file: {path}")
