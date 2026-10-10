def count_vowels(s):
    return sum(character.lower() in "aeiou" for character in s)


print(count_vowels("Programming"))
