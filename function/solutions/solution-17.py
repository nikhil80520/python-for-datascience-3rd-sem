def has_duplicates(values):
    return len(values) != len(set(values))


print(has_duplicates([1, 2, 3, 4]))
print(has_duplicates([1, 2, 2, 4]))
