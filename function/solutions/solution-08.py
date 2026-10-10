def sum_all(*args):
    total = 0
    for value in args:
        total += value
    return total


print(sum_all(1, 2, 3, 4))
print(sum_all(5, 10))
