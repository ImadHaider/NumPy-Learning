"""Insert and delete values in NumPy arrays."""
import numpy as np

values = np.array([10, 20, 30, 40])
print("Insert into 1D:", np.insert(values, 2, 99))
print("Delete from 1D:", np.delete(values, 1))

table = np.array([[1, 2], [3, 4]])
print("Insert row:", np.insert(table, 1, [5, 6], axis=0))
print("Insert column:", np.insert(table, 1, [9, 9], axis=1))
print("Delete row:", np.delete(table, 0, axis=0))
