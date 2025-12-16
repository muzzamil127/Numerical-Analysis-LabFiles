import numpy as np

def crout_lu_decomposition(A):
    n = len(A)
    L = np.zeros((n, n))      
    U = np.eye(n)             

    for i in range(n):
        for j in range(i, n):
            L[j][i] = A[j][i] - sum(L[j][k] * U[k][i] for k in range(i))

        for j in range(i + 1, n):
            U[i][j] = (A[i][j] - sum(L[i][k] * U[k][j] for k in range(i))) / L[i][i]

    return L, U


A = np.array([
    [2, 5],
    [1, 2]
], dtype=float)

L, U = crout_lu_decomposition(A)

print("Lower Triangular Matrix L:")
print(L)

print("\nUpper Triangular Matrix U:")
print(U)





