import numpy as np
marks = np.array([45, 50, 55, 60, 60, 65, 70, 75, 80, 90])
mean = np.mean(marks)
print("Q17 - Mean:", mean)
median = np.median(marks)
print("Q18 - Median:", median)

# Q19: Mode
values, counts = np.unique(marks, return_counts=True)
mode = values[np.argmax(counts)]
print("Q19 - Mode:", mode)

# Q20: Range
data_range = np.max(marks) - np.min(marks)
print("Q20 - Range:", data_range)

# Q21: Population Variance and Standard Deviation
variance = np.var(marks)
std_deviation = np.std(marks)

print("Q21 - Population Variance:", variance)
print("Q21 - Population Standard Deviation:", std_deviation)

# Q22: Verification using NumPy
print("\nQ22 - Verification using NumPy")
print("Mean:", np.mean(marks))
print("Median:", np.median(marks))
print("Mode:", mode)
print("Range:", np.ptp(marks))
print("Variance:", np.var(marks))
print("Standard Deviation:", np.std(marks))
