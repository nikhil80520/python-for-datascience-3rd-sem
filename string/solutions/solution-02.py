# Q2. Palindrome Check

text = "madam"
reversed_text = ""

for ch in text:
    reversed_text = ch + reversed_text

if text == reversed_text:
    print("Palindrome")
else:
    print("Not a Palindrome")
