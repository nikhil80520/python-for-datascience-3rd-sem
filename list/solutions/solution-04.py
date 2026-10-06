# Q4. Count Even and Odd Numbers

numbers = [1, 2, 3, 4, 5, 6]
even_count = 0
odd_count = 0

for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print(f"Even = {even_count}, Odd = {odd_count}")
