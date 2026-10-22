import numpy as np


matrix_a = np.array(
    [
        [1, 2, 3],
        [4, 5, 6],
    ]
)
matrix_b = np.array(
    [
        [1, 2],
        [3, 4],
        [5, 6],
    ]
)
product = np.dot(matrix_a, matrix_b)
print(product)
print(f"Shape = {product.shape}")
