import numpy as np


numbers = np.array([1, np.nan, 3, np.nan, 5], dtype=float)
missing_count = np.sum(np.isnan(numbers))
mean_value = np.nanmean(numbers)
numbers[np.isnan(numbers)] = mean_value
print(f"Missing = {missing_count}")
print(f"Mean = {mean_value}")
print(numbers)
