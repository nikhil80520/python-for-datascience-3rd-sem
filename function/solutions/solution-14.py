def count_even_odd(values):
    even_count = 0
    odd_count = 0
    for value in values:
        if value % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    return even_count, odd_count


even, odd = count_even_odd([1, 2, 3, 4, 5, 6])
print(f"Even = {even}, Odd = {odd}")
