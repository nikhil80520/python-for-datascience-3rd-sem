# Q7. Merge Two Lists and Remove Duplicates

list1 = [1, 2, 3]
list2 = [3, 4, 5]
merged = list1 + list2
result = []

for num in merged:
    if num not in result:
        result.append(num)

print(result)
