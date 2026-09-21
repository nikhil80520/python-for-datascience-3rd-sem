n = int(input("Enter n: "))
n = abs(n)  # Handle negative numbers if any
total = 0

while n > 0:
    total += n % 10
    n //= 10

print(f"Sum of digits = {total}")
