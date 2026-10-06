# Q8. Count Occurrences of Each Element

numbers = [1, 2, 2, 3, 1, 1]
count_map = {}

for num in numbers:
    count_map[num] = count_map.get(num, 0) + 1

for key, value in count_map.items():
    print(f"{key} = {value}")
