"""Create a NumPy array using values entered by the user."""
import numpy as np

count = int(input("How many marks do you want to enter? "))
marks_list = []

for index in range(count):
    mark = float(input(f"Enter mark {index + 1}: "))
    marks_list.append(mark)

marks = np.array(marks_list)
print("Marks array:", marks)
print("Average:", np.mean(marks))
