import numpy as np


n = 3
column = np.arange(1, n + 1).reshape(-1, 1)
row = np.arange(1, n + 1)
print(column * row)
