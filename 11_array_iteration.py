"""Iterate through arrays using loops and nditer."""
import numpy as np

values = np.array([[10, 20], [30, 40]])

print("Using nested loops:")
for row in values:
    for item in row:
        print(item)

print("Using np.nditer:")
for item in np.nditer(values):
    print(item)
