
import numpy as np

X = np.array([2, 4, 6])
Y = np.array([1, 3, 5])

print("Vector X:", X)
print("Vector Y:", Y)

print("\nAddition:", X + Y)

print("Dot Product:", np.dot(X, Y))

print("Magnitude of X:", np.linalg.norm(X))

print("Euclidean Distance:", np.linalg.norm(X - Y))
