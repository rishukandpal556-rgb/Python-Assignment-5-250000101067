source, destination = "sample.txt", "copy.txt"
with open(source, "r", encoding="utf-8") as src:
    contents = src.read()
with open(destination, "w", encoding="utf-8") as dst:
    dst.write(contents)
print(f"Copied {source} to {destination}")
