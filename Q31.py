with open("sample.txt", "r", encoding="utf-8") as file:
    text = file.read().lower()
print("Vowels:", sum(text.count(vowel) for vowel in "aeiou"))
