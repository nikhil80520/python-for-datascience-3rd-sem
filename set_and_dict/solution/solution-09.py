numbers = [1, 2, 2, 4]
message = "Has Duplicates" if len(numbers) != len(set(numbers)) else "No Duplicates"
print(message)
