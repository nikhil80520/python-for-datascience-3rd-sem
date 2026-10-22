import numpy as np


n = 5
border_matrix = np.ones((n, n))
border_matrix[1:-1, 1:-1] = 0
print(border_matrix)
