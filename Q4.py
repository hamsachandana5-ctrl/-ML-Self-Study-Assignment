
import numpy as np
from statistics import mode

marks = np.array([45, 50, 55, 60, 60,
                  65, 70, 75, 80, 90])

# Q17. Mean
print("Q17. Mean:", np.mean(marks))

# Q18. Median
print("Q18. Median:", np.median(marks))

# Q19. Mode
print("Q19. Mode:", mode(marks))

# Q20. Range
print("Q20. Range:", np.max(marks) - np.min(marks))

# Q21. Population Variance and Standard Deviation
print("Q21. Population Variance:", np.var(marks))
print("Population Standard Deviation:", np.std(marks))

# Q22. Verification using NumPy
print("\nQ22. Verification:")
print("Mean:", np.mean(marks))
print("Median:", np.median(marks))
print("Mode:", mode(marks))
print("Variance:", np.var(marks))
print("Standard Deviation:", np.std(marks))
