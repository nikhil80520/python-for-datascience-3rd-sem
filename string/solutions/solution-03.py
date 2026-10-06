# Q3. Count Vowels and Consonants

text = "Programming"
text = text.lower()
vowels = 0
consonants = 0

for ch in text:
    if ch.isalpha():
        if ch in "aeiou":
            vowels += 1
        else:
            consonants += 1

print(f"Vowels = {vowels}, Consonants = {consonants}")
