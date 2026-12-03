import os
path = input("Path to check: ")
if os.path.exists(path):
    print("Exists; size in bytes:", os.path.getsize(path))
else:
    print("Path does not exist.")
