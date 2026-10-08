text = "banana"
character_frequency = {}

for character in text:
    character_frequency[character] = character_frequency.get(character, 0) + 1

print(character_frequency)
