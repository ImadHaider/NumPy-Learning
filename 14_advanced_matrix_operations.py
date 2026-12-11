"""Transpose, axis swapping, inverse, powers, and determinant."""
import numpy as np

matrix = np.array([[1, 2], [3, 4]])
print("Transpose:", matrix.T)
print("Swap axes:", np.swapaxes(matrix, 0, 1))
print("Determinant:", np.linalg.det(matrix))
print("Inverse:", np.linalg.inv(matrix))
print("Matrix power 2:", np.linalg.matrix_power(matrix, 2))

# Inverse requires a square, non-singular matrix.
