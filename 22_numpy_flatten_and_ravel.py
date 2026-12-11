"""Convert multidimensional arrays into one-dimensional arrays."""
import numpy as np

marks = np.array([[85, 72, 90], [66, 78, 88], [91, 55, 73]])

flat_copy = marks.flatten()
flat_view = marks.ravel()

print("flatten:", flat_copy, flat_copy.shape)
print("ravel:", flat_view, flat_view.shape)

flat_copy[0] = 95
print("Original after changing flatten result:", marks)

# ravel returns a view when possible, so changes may affect the source.
flat_view[1] = 99
print("Original after changing ravel result:", marks)
