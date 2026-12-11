"""Examples of commonly used NumPy functions."""
import numpy as np

values = np.array([45, 12, 78, 33, 90, 12, 56])

print("Zeros:", np.zeros(4))
print("Ones:", np.ones(4))
print("Range:", np.arange(1, 10, 2))
print("Evenly spaced:", np.linspace(0, 1, 5))
print("Sum:", np.sum(values))
print("Mean:", np.mean(values))
print("Maximum:", np.max(values))
print("Minimum:", np.min(values))
print("Index of maximum:", np.argmax(values))
print("Index of minimum:", np.argmin(values))
print("Sorted:", np.sort(values))
print("Unique:", np.unique(values))
print("Indexes greater than 50:", np.where(values > 50))
