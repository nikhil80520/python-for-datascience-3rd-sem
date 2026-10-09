def largest(*args):
    if not args:
        raise ValueError("largest() requires at least one value")

    largest_value = args[0]
    for value in args[1:]:
        if value > largest_value:
            largest_value = value
    return largest_value


print(largest(12, 45, 7, 23))
