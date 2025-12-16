import numpy as np

def matrix_inverse(L, U):
    n = len(L)
    I = np.eye(n)  
    Y = np.zeros((n, n))
    for i in range(n):
        Y[i][i] = 1
        for j in range(i):
            Y[i] -= L[i][j] * Y[j]

    X = np.zeros((n, n))
    for i in range(n - 1, -1, -1):
        X[i] = Y[i]
        for j in range(i + 1, n):
            X[i] -= U[i][j] * X[j]
        X[i] /= U[i][i]

    return X
