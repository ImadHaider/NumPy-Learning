"""Change array shape while preserving the number of elements."""
import numpy as np

marks = np.array([45, 78, 92, 33, 67, 88, 55, 91, 72, 40, 85, 29])
print("Original shape:", marks.shape)

matrix_3x4 = marks.reshape(3, 4)
print(matrix_3x4)
print("Shape:", matrix_3x4.shape)
print("Size:", matrix_3x4.size)

matrix_2x6 = marks.reshape(2, 6)
print(matrix_2x6)

# reshape requires the new shape to contain the same total number of items.
