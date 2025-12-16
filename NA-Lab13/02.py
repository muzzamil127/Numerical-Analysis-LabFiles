import numpy as np
def doolittle_lu_decomposition(A):
    n = len(A)
    L = np.eye(n)
    U = np.zeros((n, n))
    for i in range(n):
        for j in range(i, n):
            U[i][j] = A[i][j] - sum(L[i][k] * U[k][j] for k in range(i))
        for j in range(i + 1, n):
            L[j][i] = (A[j][i] - sum(L[j][k] * U[k][i] for k in range(i))) / U[i][i]
    return L, U
def determinant_from_U(U):
    return np.prod(np.diagonal(U))
def matrix_inverse(L, U):
    n = len(L)
    I = np.eye(n)
    Y = np.zeros((n, n))
    for i in range(n):
        Y[i] = I[i]
        for j in range(i):
            Y[i] -= L[i][j] * Y[j]
        Y[i] /= L[i][i]
    X = np.zeros((n, n))
    for i in range(n - 1, -1, -1):
        X[i] = Y[i]
        for j in range(i + 1, n):
            X[i] -= U[i][j] * X[j]
        X[i] /= U[i][i]
    return X
A1 = np.array([[2, 1, -1],
               [-3, -1, 2],
               [-2, 1, 2]], dtype=float)
L1, U1 = doolittle_lu_decomposition(A1)
det1 = determinant_from_U(U1)
inv1 = matrix_inverse(L1, U1)
print("First Matrix:")
print(A1)
print("\nDeterminant:", det1)
print("Inverse:\n", inv1)
A2 = np.array([[1, 1, 1],
               [4, 3, -1],
               [-3, 5, 3]], dtype=float)
L2, U2 = doolittle_lu_decomposition(A2)
det2 = determinant_from_U(U2)
inv2 = matrix_inverse(L2, U2)
print("\nSecond Matrix:")
print(A2)
print("\nDeterminant:", det2)
print("Inverse:\n", inv2)