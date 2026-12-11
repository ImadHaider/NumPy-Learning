"""Unique values, frequency counts, resize, and shuffle."""
import numpy as np

marks = np.array([50, 60, 50, 70, 80, 60, 90, 50, 70])
values, counts = np.unique(marks, return_counts=True)
print("Unique marks:", values)
print("Frequencies:", counts)

print("Resize to 3x3:", np.resize(marks, (3, 3)))
print("Resize to 2x4:", np.resize(marks, (2, 4)))

ages = np.array([18, 19, 18, 20, 21, 19, 18, 22, 20, 19, 21, 18])
age_values, age_counts = np.unique(ages, return_counts=True)
print("Unique ages:", age_values)
print("Age frequencies:", age_counts)

np.random.shuffle(ages)  # Shuffles the array in place.
print("Shuffled ages:", ages)

data = np.array([10, 20, 30, 40, 50, 60, 70, 80])
np.random.shuffle(data)
print("Shuffled data:", data)
