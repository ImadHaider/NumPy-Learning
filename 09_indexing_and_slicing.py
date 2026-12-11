"""Indexing and slicing 1D, 2D, and 3D arrays."""
import numpy as np

one_d = np.array([10, 20, 30, 40, 50, 60])
print("First:", one_d[0])
print("Last:", one_d[-1])
print("Slice:", one_d[1:4])
print("Every second element:", one_d[::2])
print("Reverse:", one_d[::-1])

two_d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("One row:", two_d[1])
print("One item:", two_d[1, 2])
print("Selected columns:", two_d[:, 1:])

three_d = np.arange(24).reshape(2, 3, 4)
print("3D array:", three_d)
print("First 2D block:", three_d[0])
