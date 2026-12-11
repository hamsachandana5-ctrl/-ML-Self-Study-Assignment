import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
study_hours = [2, 3, 4, 5, 6, 7]
marks = [40, 45, 50, 60, 65, 75]
data = pd.DataFrame({
    "Study Hours": study_hours,
    "Marks": marks
})
correlation = np.corrcoef(study_hours, marks)[0, 1]
print("Q29 - Correlation Coefficient:", correlation)
plt.scatter(study_hours, marks)
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.grid()
plt.show()

print("\nQ31 - Correlation Matrix:")
print(data.corr())

# Q32: Identify correlation
print("\nQ32 - Correlation Type:")

if correlation > 0:
    print("Positive Correlation")
elif correlation < 0:
    print("Negative Correlation")
else:
    print("No Correlation")
