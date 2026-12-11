"""NumPy introduction: creating arrays and checking basic information."""
import numpy as np

print("NumPy version:", np.__version__)

# Convert Python lists into NumPy arrays.
numbers = np.array([10, 20, 30, 40])
print("Array:", numbers)
print("Type:", type(numbers))
print("Dimensions:", numbers.ndim)
print("Shape:", numbers.shape)
print("Total elements:", numbers.size)
