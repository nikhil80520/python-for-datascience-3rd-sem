n = int(input("Enter n: "))
reversed_num = 0

while n > 0:
    reversed_num = reversed_num * 10 + (n % 10)
    n //= 10

print(f"Reversed number = {reversed_num}")
