def fibonacci(n):
    series = []
    first, second = 0, 1
    for _ in range(n):
        series.append(first)
        first, second = second, first + second
    return series


print(fibonacci(6))
