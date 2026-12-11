"""Generate random values with NumPy."""
import numpy as np

# Random floating-point values in [0, 1).
print("ranf:", np.random.ranf(4))
print("rand:", np.random.rand(5))
print("ranf with 10 values:", np.random.ranf(10))

# Scale random values into a chosen interval.
print("Values in [1, 2):", 1 + np.random.rand(5) * (2 - 1))
print("Values in [10, 20):", 10 + np.random.rand(8) * (20 - 10))

# Standard normal distribution; values can be negative.
print("randn:", np.random.randn(5))

# Random integers: lower bound included, upper bound excluded.
print("Random integers:", np.random.randint(1, 101, 10))

student_scores = np.random.randint(1, 101, 100)
print("Scores:", student_scores)
print("Average:", np.mean(student_scores))
print("Maximum:", np.max(student_scores))
print("Minimum:", np.min(student_scores))
print("Scores >= 80:", student_scores[student_scores >= 80])
