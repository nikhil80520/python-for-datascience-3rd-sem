def calculate(a, b):
    def add():
        return a + b

    return add()


print(calculate(10, 20))
