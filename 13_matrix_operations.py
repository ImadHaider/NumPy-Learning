"""Matrix multiplication and dot products."""
import numpy as np

first = np.array([[1, 2], [3, 4]])
second = np.array([[5, 6], [7, 8]])

print("Element-wise multiplication:", first * second)
print("Matrix product:", np.dot(first, second))
print("Matrix product with @:", first @ second)

# Weighted marks example: assignment, midterm, final.
marks = np.array([[78, 82, 90], [65, 70, 76], [92, 88, 94]])
weights = np.array([0.20, 0.30, 0.50])
print("Weighted scores:", np.dot(marks, weights))
