import numpy as np


matrix = np.array(
    [
        [1, 2, 3],
        [4, 5, 6],
    ]
)
print(f"Row sums = {np.sum(matrix, axis=1)}")
print(f"Column sums = {np.sum(matrix, axis=0)}")
