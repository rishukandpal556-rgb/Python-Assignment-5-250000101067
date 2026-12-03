import os
folder = input("Directory path (blank for current directory): ").strip() or "."
for name in os.listdir(folder):
    print(name)
