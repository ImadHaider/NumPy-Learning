"""Aggregation, cumulative operations, and axis examples."""
import numpy as np

marks = np.array([[70, 80, 90], [60, 75, 85], [88, 92, 95]])

print("Sum:", np.sum(marks))
print("Mean:", np.mean(marks))
print("Maximum:", np.max(marks))
print("Minimum:", np.min(marks))
print("Square root:", np.sqrt(marks))
print("Cumulative sum:", np.cumsum(marks))
print("Column totals (axis=0):", np.sum(marks, axis=0))
print("Row totals (axis=1):", np.sum(marks, axis=1))

# Select marks above 80.
print("Marks above 80:", marks[marks > 80])
