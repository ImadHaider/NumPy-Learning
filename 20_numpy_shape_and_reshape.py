"""Shape, reshape, size, and row-wise statistics."""
import numpy as np

marks = np.array([45, 78, 92, 33, 67, 88, 55, 91, 72, 40, 85, 29])
print("Original shape:", marks.shape)

matrix = marks.reshape(3, 4)
print(matrix)
print("Shape:", matrix.shape)
print("Size:", matrix.size)

data = np.array([
    45, 78, 92, 33, 67, 88, 55, 91,
    72, 40, 85, 29, 76, 95, 61, 50,
    89, 70, 82, 63, 97, 44, 71, 86
])

for new_shape in ((4, 6), (3, 8), (2, 12), (6, 4)):
    reshaped = data.reshape(new_shape)
    print(f"Shape {new_shape}:\n", reshaped)

rows = data.reshape(4, 6)
print("Row maximums:", np.max(rows, axis=1))
print("Row minimums:", np.min(rows, axis=1))
print("Row means:", np.mean(rows, axis=1))
