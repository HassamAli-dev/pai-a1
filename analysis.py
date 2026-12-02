import numpy as np
import os

# Part (c): Load the data
print("\n========== PART (c): LOAD THE DATA ==========")

file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.csv")

try:
    data = np.loadtxt(
        file_path,
        delimiter=",",
        skiprows=1,
        dtype=int
    )
    print("Data loaded successfully!")

except FileNotFoundError:
    print("Error: students.csv file was not found.")
    raise SystemExit

print(data)


# Part (d): Inspect the array
print("\n========== PART (d): INSPECT THE ARRAY ==========")

print("Shape:", data.shape)
print("Number of dimensions:", data.ndim)
print("Size:", data.size)
print("Data type:", data.dtype)

# Store the four assessment columns
marks = data[:, 1:5]

print("\nFour assessment marks:")
print(marks)


# Part (e): Indexing and slicing
print("\n========== PART (e): INDEXING AND SLICING ==========")

# 1. Complete row of the 10th student
print("\n1. Complete row of the 10th student:")
print(data[9])

# 2. First 5 rows
print("\n2. First 5 rows:")
print(data[:5])

# 3. Midterm and final marks of the last 5 students
print("\n3. Midterm and final marks of the last 5 students:")
print(data[-5:, 3:5])

# 4. Final marks of every 4th student
print("\n4. Final marks of every 4th student:")
print(data[::4, 4])

# 5. Rows 11 to 20 with quiz and midterm columns
print("\n5. Rows 11 to 20 with quiz and midterm marks:")
print(data[10:20, [1, 3]])


# Part (f): Statistics
print("\n========== PART (f): STATISTICS ==========")

print("Mean:", np.mean(marks, axis=0))
print("Median:", np.median(marks, axis=0))
print("Standard Deviation:", np.std(marks, axis=0))
print("Highest Marks:", np.max(marks, axis=0))
print("Lowest Marks:", np.min(marks, axis=0))


# Part (g): Totals and results
print("\n========== PART (g): TOTALS AND RESULTS ==========")

# Weightage of each assessment
weights = np.array([0.20, 0.10, 0.30, 0.40])

# Calculate weighted total using np.dot
totals = np.dot(marks, weights)

print("Weighted totals of all students:")
print(totals)

# Highest, lowest and average total
print("\nHighest total:", np.max(totals))
print("Lowest total:", np.min(totals))
print("Average total:", np.mean(totals))

# Count students who passed
passed = np.sum(totals >= 50)
print("Number of students who passed:", passed)

# Find the topper
topper_position = np.argmax(totals)
topper_id = data[topper_position, 0]

print("Topper Student ID:", topper_id)
print("Topper's total:", totals[topper_position])


# Part (h): Reshape, stack and split
print("\n========== PART (h): RESHAPE, STACK AND SPLIT ==========")

# Reshape totals into a column
totals_column = totals.reshape(-1, 1)

# Add totals as the last column
new_data = np.hstack((data, totals_column))

print("New array with weighted totals:")
print(new_data)

print("\nNew array shape:", new_data.shape)

# Split the array into two equal halves
first_half, second_half = np.vsplit(new_data, 2)

# Calculate average total of both halves
first_average = np.mean(first_half[:, -1])
second_average = np.mean(second_half[:, -1])

print("\nAverage total of first half:", first_average)
print("Average total of second half:", second_average)