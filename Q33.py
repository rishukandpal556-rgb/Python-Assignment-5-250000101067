with open("sample.txt", "r", encoding="utf-8") as file:
    text = file.read()
print("Digits:", sum(ch.isdigit() for ch in text))
print("Special characters:", sum(not ch.isalnum() and not ch.isspace() for ch in text))
