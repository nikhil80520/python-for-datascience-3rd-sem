# Q8. Most Frequent Character

text = "banana"
frequency = {}

for ch in text:
    frequency[ch] = frequency.get(ch, 0) + 1

most_frequent = max(frequency, key=frequency.get)
print(most_frequent)
