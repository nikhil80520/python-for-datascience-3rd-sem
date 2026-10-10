def reverse_list(values):
    reversed_values = []
    for index in range(len(values) - 1, -1, -1):
        reversed_values.append(values[index])
    return reversed_values


print(reverse_list([1, 2, 3, 4, 5]))
