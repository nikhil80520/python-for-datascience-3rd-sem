# Q10. Toggle Case (without swapcase())

text = "Hello World"
result = ""

for ch in text:
    if ch.isupper():
        result += ch.lower()
    elif ch.islower():
        result += ch.upper()
    else:
        result += ch

print(result)
