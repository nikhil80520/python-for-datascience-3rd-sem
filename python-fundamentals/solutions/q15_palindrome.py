n = int(input("Enter n: "))
original = n
reversed_num = 0

temp = n
while temp > 0:
    reversed_num = reversed_num * 10 + (temp % 10)
    temp //= 10

if original == reversed_num:
    print("Palindrome")
else:
    print("Not a Palindrome")
