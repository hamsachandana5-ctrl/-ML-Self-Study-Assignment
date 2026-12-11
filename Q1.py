
import numpy as np

A = np.array([[2, 4],
              [3, 5],
              [4, 6]])

B = np.array([[1, 3],
              [2, 4],
              [5, 3]])

print("Matrix A:\n", A)
print("Matrix B:\n", B)

print("\nAddition (A + B):\n", A + B)

print("\nSubtraction (A - B):\n", A - B)

print("\nTranspose of A:\n", A.T)

print("\nDimensions of A:", A.shape)
print("Dimensions of B:", B.shape)

if A.shape[1] == B.shape[0]:
    print("\nMatrix Multiplication:\n", np.matmul(A, B))
else:
    print("\nMatrix multiplication is not possible.")

if A.shape[0] == A.shape[1]:
    print("\nDeterminant:", np.linalg.det(A))
    print("\nInverse:\n", np.linalg.inv(A))
else:
    print("\nDeterminant is undefined.")
    print("Inverse is undefined.")
