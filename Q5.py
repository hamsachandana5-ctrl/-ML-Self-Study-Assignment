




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



# Number of balls
red = 5
blue = 3
green = 2

total = red + blue + green

# Q23. Probability of selecting red
p_red = red / total
print("Q23. Probability of Red:", p_red)

# Q24. Probability of selecting blue
p_blue = blue / total
print("Q24. Probability of Blue:", p_blue)

# Q25. Probability of selecting green
p_green = green / total
print("Q25. Probability of Green:", p_green)

# Q26. Probability of red or blue
p_red_blue = (red + blue) / total
print("Q26. Probability of Red or Blue:", p_red_blue)

# Q27. Probability of not selecting green
p_not_green = (total - green) / total
print("Q27. Probability of Not Green:", p_not_green)

# Q28. Verification
print("\nQ28. Verification:")
print("Total Probability:", p_red + p_blue + p_green)
