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
def solve_equations(L, U, b):
    n = len(b)
    y = np.zeros(n)
    x = np.zeros(n)
    for i in range(n):
        y[i] = b[i]
        for j in range(i):
            y[i] -= L[i][j] * y[j]
        y[i] /= L[i][i]
    for i in range(n - 1, -1, -1):
        x[i] = y[i]
        for j in range(i + 1, n):
            x[i] -= U[i][j] * x[j]
        x[i] /= U[i][i]
    return x
A1 = np.array([[2, 5],
               [1, 2]], dtype=float)
b1 = np.array([21, 8], dtype=float)
L1, U1 = doolittle_lu_decomposition(A1)
x1 = solve_equations(L1, U1, b1)
print("Solution of first system (2x + 5y = 21, x + 2y = 8):")
print("x, y =", x1)
A2 = np.array([[2, 3, -1],
               [3, 2, 1],
               [1, -5, 3]], dtype=float)
b2 = np.array([5, 10, 0], dtype=float)
L2, U2 = doolittle_lu_decomposition(A2)
x2 = solve_equations(L2, U2, b2)
print("\nSolution of second system (2x + 3y – z = 5, 3x + 2y + z = 10, x - 5y + 3z = 0):")
print("x, y, z =", x2)