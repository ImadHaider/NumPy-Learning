"""Join and split NumPy arrays."""
import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print("Concatenate:", np.concatenate((a, b)))
print("Stack:", np.stack((a, b)))
print("Split:", np.array_split(np.array([1, 2, 3, 4, 5]), 2))

# concatenate joins along an existing axis; stack adds a new axis.
