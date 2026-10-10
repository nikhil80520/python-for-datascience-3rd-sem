def second_largest(values):
    if len(values) < 2:
        raise ValueError("at least two values are required")

    largest = second = None
    for value in values:
        if largest is None or value > largest:
            second = largest
            largest = value
        elif value != largest and (second is None or value > second):
            second = value

    if second is None:
        raise ValueError("the list must contain two distinct values")
    return second


print(second_largest([10, 25, 3, 47, 18]))
