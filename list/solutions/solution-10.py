# Q10. Split a List into Two Halves

numbers = [1, 2, 3, 4, 5, 6]
mid = (len(numbers) + 1) // 2
first_half = numbers[:mid]
second_half = numbers[mid:]

print(f"First Half = {first_half}, Second Half = {second_half}")
