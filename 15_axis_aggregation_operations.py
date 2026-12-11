"""Aggregate rows and columns using the axis argument."""
import numpy as np

marks = np.array([[80, 70, 90], [60, 85, 75], [95, 88, 92]])

print("Column sums:", np.sum(marks, axis=0))
print("Row sums:", np.sum(marks, axis=1))
print("Column means:", np.mean(marks, axis=0))
print("Row means:", np.mean(marks, axis=1))
print("Row maximums:", np.max(marks, axis=1))
print("Row minimums:", np.min(marks, axis=1))
