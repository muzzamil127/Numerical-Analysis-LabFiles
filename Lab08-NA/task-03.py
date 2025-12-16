import math
x = [1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6]
y0 = [7.989, 8.403, 8.781, 9.129, 9.451, 9.750, 10.031]
n = len(x)
y = [[0.0]*n for _ in range(n)]
for i in range(n):
    y[i][0] = y0[i]
for i in range(1, n):
    for j in range(n - i):
        y[j][i] = y[j+1][i-1] - y[j][i-1]
h = x[1] - x[0]
xp = 1.1
index = x.index(xp)
sum_val = 0.0
sign = 1
for i in range(1, n - index):
    term = y[index][i] / i
    sum_val += sign * term
    sign = -sign
forward_derivative = sum_val / h
yb = [[0.0]*n for _ in range(n)]
for i in range(n):
    yb[i][0] = y0[i]
for k in range(1, n):
    for j in range(k, n):
        yb[j][k] = yb[j][k-1] - yb[j-1][k-1]
xp2 = 1.6
index2 = x.index(xp2)
sum_val2 = 0.0
for i in range(1, index2 + 1):
    term = yb[index2][i] / i
    sum_val2 += term
backward_derivative = sum_val2 / h
print(f"First Derivative (Forward Difference) at x = 1.1 : {forward_derivative:.4f}")
print(f"First Derivative (Backward Difference) at x = 1.6 : {backward_derivative:.4f}")
