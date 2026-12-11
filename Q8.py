import numpy as np

# Create two vectors
X = np.array([2, 4, 6])
Y = np.array([1, 3, 5])

# 1. Addition
addition = X + Y

# 2. Dot Product
dot_product = np.dot(X, Y)

# 3. Magnitude (Euclidean Norm)
magnitude = np.linalg.norm(X)

# 4. Euclidean Distance
distance = np.linalg.norm(X - Y)

# Display results
print("Vector X:", X)
print("Vector Y:", Y)

print("Addition of X and Y:", addition)
print("Dot Product:", dot_product)
print("Magnitude of X:", magnitude)
print("Euclidean Distance:", distance)