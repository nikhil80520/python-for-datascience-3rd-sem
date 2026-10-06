# Q6. Second Largest Element

numbers = [10, 25, 3, 47, 18]
largest = None
second_largest = None

for num in numbers:
    if largest is None or num > largest:
        second_largest = largest
        largest = num
    elif second_largest is None or num > second_largest:
        second_largest = num

print(f"Second Largest = {second_largest}")
