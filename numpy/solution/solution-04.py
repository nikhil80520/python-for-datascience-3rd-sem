import numpy as np


numbers = np.array([12, 55, 60, 7, 84, 49, 71, 100])
numbers[numbers > 50] = 0
print(numbers)
