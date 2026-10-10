def common_elements(first, second):
    return sorted(set(first) & set(second))


print(common_elements([1, 2, 3, 4], [3, 4, 5, 6]))
