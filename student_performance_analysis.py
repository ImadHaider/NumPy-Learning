"""Student Performance Analysis using NumPy.

Dataset columns:
Student ID, Attendance (%), Assignment, Midterm, Final, Study Hours.
"""
import numpy as np

students = np.array([
    [101, 85, 78, 82, 90, 4],
    [102, 72, 65, 70, 76, 3],
    [103, 95, 92, 88, 94, 6],
    [104, 60, 55, 62, 58, 2],
    [105, 88, 81, 79, 85, 5],
    [106, 76, 68, 74, 80, 3],
    [107, 91, 89, 95, 92, 7],
    [108, 67, 60, 64, 70, 2],
])

STUDENT_ID = 0
ATTENDANCE = 1
ASSIGNMENT = 2
MIDTERM = 3
FINAL = 4
STUDY_HOURS = 5
SUBJECT_COLUMNS = slice(ASSIGNMENT, FINAL + 1)

def section(title):
    print(f"\n{'=' * 12} {title} {'=' * 12}")

section("Dataset overview")
print("Shape:", students.shape)
print("Dimensions:", students.ndim)
print("Total values:", students.size)
print("Student IDs:", students[:, STUDENT_ID])
print("Attendance:", students[:, ATTENDANCE])
print("Final marks:", students[:, FINAL])
print("Student 103 record:", students[2])
print("Student 104 final mark:", students[3, FINAL])

section("Basic performance averages")
for label, column in (
    ("Assignment", ASSIGNMENT),
    ("Midterm", MIDTERM),
    ("Final", FINAL),
):
    scores = students[:, column]
    print(f"{label} average:", np.mean(scores))

subject_marks = students[:, SUBJECT_COLUMNS]
print("Per-student subject average:", np.mean(subject_marks, axis=1))

section("Highest and lowest final marks")
final_marks = students[:, FINAL]
highest_index = np.argmax(final_marks)
lowest_index = np.argmin(final_marks)
print("Highest final mark:", final_marks[highest_index],
      "| Student ID:", students[highest_index, STUDENT_ID])
print("Lowest final mark:", final_marks[lowest_index],
      "| Student ID:", students[lowest_index, STUDENT_ID])

section("Filtering")
print("Final marks above 80:", students[final_marks > 80])
print("Attendance above 80:", students[students[:, ATTENDANCE] > 80])
print("Study hours >= 5:", students[students[:, STUDY_HOURS] >= 5])
print("Attendance > 80 and final > 80:",
      students[(students[:, ATTENDANCE] > 80) & (students[:, FINAL] > 80)])
print("Attendance < 70 and final < 70:",
      students[(students[:, ATTENDANCE] < 70) & (students[:, FINAL] < 70)])
print("All three subject scores >= 80:",
      students[np.all(subject_marks >= 80, axis=1)])
print("Attendance > 80 or study hours >= 6:",
      students[(students[:, ATTENDANCE] > 80) | (students[:, STUDY_HOURS] >= 6)])

section("Descriptive statistics")
for label, column in (("Assignment", ASSIGNMENT),
                      ("Midterm", MIDTERM),
                      ("Final", FINAL)):
    values = students[:, column]
    print(label, "mean:", np.mean(values),
          "median:", np.median(values),
          "standard deviation:", np.std(values),
          "variance:", np.var(values))

section("Outlier detection using IQR")
for label, column in (("Assignment", ASSIGNMENT), ("Final", FINAL)):
    values = students[:, column]
    q1, q3 = np.percentile(values, [25, 75])
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    outliers = values[(values < lower) | (values > upper)]
    print(f"{label}: Q1={q1}, Q3={q3}, IQR={iqr}")
    print("Bounds:", lower, "to", upper, "| Outliers:", outliers)

section("Correlation")
for label, column in (("Attendance vs Final", ATTENDANCE),
                      ("Study hours vs Final", STUDY_HOURS),
                      ("Assignment vs Final", ASSIGNMENT),
                      ("Midterm vs Final", MIDTERM)):
    corr_matrix = np.corrcoef(students[:, column], final_marks)
    print(label, "correlation:", corr_matrix[0, 1])

section("Weighted performance score")
weights = np.array([0.20, 0.30, 0.50])
weighted_scores = np.dot(subject_marks, weights)
print("Weights (assignment, midterm, final):", weights)
print("Weighted scores:", weighted_scores)

best_index = np.argmax(weighted_scores)
worst_index = np.argmin(weighted_scores)
print("Highest weighted score:", weighted_scores[best_index],
      "| Student ID:", students[best_index, STUDENT_ID])
print("Lowest weighted score:", weighted_scores[worst_index],
      "| Student ID:", students[worst_index, STUDENT_ID])

section("Performance categories")
excellent = weighted_scores >= 85
good = (weighted_scores >= 75) & (weighted_scores < 85)
needs_improvement = weighted_scores < 75
for label, mask in (("Excellent", excellent),
                    ("Good", good),
                    ("Needs improvement", needs_improvement)):
    print(label, "IDs:", students[mask, STUDENT_ID])
    print(label, "scores:", weighted_scores[mask])

section("Above and below class weighted average")
class_weighted_average = np.mean(weighted_scores)
print("Class weighted average:", class_weighted_average)
print("Above average IDs:",
      students[weighted_scores > class_weighted_average, STUDENT_ID])
print("Below average IDs:",
      students[weighted_scores < class_weighted_average, STUDENT_ID])

section("Student ranking")
ranking = np.argsort(weighted_scores)[::-1]
for position, index in enumerate(ranking, start=1):
    print("Rank:", position,
          "| Student ID:", students[index, STUDENT_ID],
          "| Weighted score:", weighted_scores[index])

section("Subject-wise analysis")
print("Subject averages (assignment, midterm, final):",
      np.mean(subject_marks, axis=0))
subject_labels = ("Assignment", "Midterm", "Final")
subject_max_indices = np.argmax(subject_marks, axis=0)
for subject_index, label in enumerate(subject_labels):
    student_index = subject_max_indices[subject_index]
    print(label, "highest mark:", subject_marks[student_index, subject_index],
          "| Student ID:", students[student_index, STUDENT_ID])

section("Attendance and study-hour checks")
attendance_and_final = students[:, [ATTENDANCE, FINAL]]
print("Attendance and final columns:", attendance_and_final)
print("Average final mark:", np.mean(attendance_and_final[:, 1]))
attendance_and_hours = students[:, [ATTENDANCE, STUDY_HOURS]]
print("Average of attendance and study-hour columns:",
      np.mean(attendance_and_hours, axis=0))
active_indices = np.where(students[:, STUDY_HOURS] >= 4)[0]
print("IDs and final marks for study hours >= 4:",
      students[active_indices][:, [STUDENT_ID, FINAL]])
