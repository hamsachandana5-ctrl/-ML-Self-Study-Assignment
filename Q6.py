import numpy as np

A = np.array([
    [2, 4],
    [3, 5],
    [4, 6]
])

print("Matrix A:")
print(A)

if A.shape[0] == A.shape[1]:
    print("Inverse of A:")
    print(np.linalg.inv(A))
else:
    print("Inverse does not exist because A is not a square matrix.")