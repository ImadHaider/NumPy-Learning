"""Understand the difference between copy and view."""
import numpy as np

original = np.array([10, 20, 30, 40])
copied = original.copy()
viewed = original.view()

copied[0] = 999
print("Original after changing copy:", original)
print("Copy:", copied)

viewed[1] = 888
print("Original after changing view:", original)
print("View:", viewed)

# Slicing usually creates a view.
slice_view = original[1:3]
slice_copy = original[1:3].copy()
