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

A = np.array([[2, 5],
              [1, 2]], dtype=float)

L, U = doolittle_lu_decomposition(A)

print("Matrix L:")
print(L)
print("Matrix U:")
print(U)
