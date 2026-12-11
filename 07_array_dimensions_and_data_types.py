"""Array dimensions, data types, and item sizes."""
import numpy as np

one_d = np.array([1, 2, 3])
two_d = np.array([[1, 2], [3, 4]])
three_d = np.array([[[1, 2], [3, 4]]])

for array in (one_d, two_d, three_d):
    print("Array:", array)
    print("Dimensions:", array.ndim)
    print("Shape:", array.shape)
    print("Data type:", array.dtype)
    print("Item size (bytes):", array.itemsize)
    print()

decimal_values = np.array([1.2, 2.8, 3.5])
integers = decimal_values.astype(int)
print("Converted to integers:", integers)
