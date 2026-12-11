"""Filtering, sorting, and searching arrays."""
import numpy as np

marks = np.array([45, 78, 92, 33, 67, 88, 55, 91, 72, 40])

print("Marks at least 80:", marks[marks >= 80])
print("Indexes at least 80:", np.where(marks >= 80))
print("Sorted:", np.sort(marks))

sorted_marks = np.sort(marks)
position = np.searchsorted(sorted_marks, 80)
print("Insertion position for 80:", position)

# searchsorted expects the input array to be sorted.
print("Top three marks:", sorted_marks[-3:])
