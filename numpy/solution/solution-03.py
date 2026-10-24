import numpy as np


numbers = np.array([1, 2, 3, 4, 5, 6])
even_numbers = numbers[numbers % 2 == 0]
odd_numbers = numbers[numbers % 2 != 0]
print(f"Even = {len(even_numbers)}")
print(f"Odd = {len(odd_numbers)}")
