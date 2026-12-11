"""Array arithmetic and NumPy broadcasting."""
import numpy as np

a = np.array([10, 20, 30])
b = np.array([1, 2, 3])
print("Element-wise addition:", a + b)
print("Multiply by scalar:", a * 2)

scores = np.array([[60, 70, 80], [75, 85, 95]])
bonus = np.array([5, 3, 2])
print("Broadcasting a row across each student:", scores + bonus)
