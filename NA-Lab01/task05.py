import numpy as np

# Input for first matrix
r1 = int(input("Enter number of rows for first matrix: "))
c1 = int(input("Enter number of columns for first matrix: "))
print("Enter elements of first matrix row-wise:")
matrix1 = [[int(input()) for _ in range(c1)] for _ in range(r1)]

# Input for second matrix
r2 = int(input("Enter number of rows for second matrix: "))
c2 = int(input("Enter number of columns for second matrix: "))
print("Enter elements of second matrix row-wise:")
matrix2 = [[int(input()) for _ in range(c2)] for _ in range(r2)]

# Convert lists to numpy arrays
A = np.array(matrix1)
B = np.array(matrix2)

# Display matrices
print("\nMatrix A:\n", A)
print("Matrix B:\n", B)

# Addition and Subtraction
if A.shape == B.shape:
    print("\nAddition:\n", A + B)
    print("\nSubtraction:\n", A - B)
else:
    print("\nAddition and Subtraction not possible (matrices must be same size).")

# Multiplication
if A.shape[1] == B.shape[0]:
    print("\nMultiplication:\n", A @ B)
else:
    print("\nMultiplication not possible (columns of A != rows of B).")

# Element-wise Division
try:
    print("\nDivision (Element-wise):\n", A / B)
except:
    print("\nDivision not possible (dimension mismatch or division by zero).")
