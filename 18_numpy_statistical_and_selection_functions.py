"""Statistical and selection functions using student marks."""
import numpy as np

marks = np.array([45, 78, 92, 33, 67, 88, 55, 91, 72, 40, 85, 29, 76, 95, 61])

print("Maximum Marks:", np.max(marks))
print("Minimum Marks:", np.min(marks))
print("Average Marks:", np.mean(marks))
print("Indexes of marks >= 80:", np.where(marks >= 80))
print("Actual marks >= 80:", marks[marks >= 80])
print("Sorted Marks:", np.sort(marks))
print("Unique Marks:", np.unique(marks))
