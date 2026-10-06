# Q1. Find the Largest and Smallest Element

numbers = [12, 45, 7, 23, 56]
largest = numbers[0]
smallest = numbers[0]

for num in numbers[1:]:
    if num > largest:
        largest = num
    if num < smallest:
        smallest = num

print(f"Largest = {largest}, Smallest = {smallest}")
