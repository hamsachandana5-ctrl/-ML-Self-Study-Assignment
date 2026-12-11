red = 5
blue = 3
green = 2

# Total number of balls
total = red + blue + green

# Q23: Probability of Red
p_red = red / total
print("Q23 - Probability of Red:", p_red)

# Q24: Probability of Blue
p_blue = blue / total
print("Q24 - Probability of Blue:", p_blue)

# Q25: Probability of Green
p_green = green / total
print("Q25 - Probability of Green:", p_green)

# Q26: Probability of Red or Blue
p_red_or_blue = (red + blue) / total
print("Q26 - Probability of Red or Blue:", p_red_or_blue)

# Q27: Probability of not Green
p_not_green = (red + blue) / total
print("Q27 - Probability of Not Green:", p_not_green)

# Q28: Verification
print("\nQ28 - Verification")
print("Total Probability:", p_red + p_blue + p_green)
print("Red or Blue:", p_red_or_blue)
print("Not Green:", p_not_green)
