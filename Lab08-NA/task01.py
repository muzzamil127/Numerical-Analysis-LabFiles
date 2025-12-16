import math

x = [0.0, 0.1, 0.2, 0.3, 0.4]
f = [1.0000, 0.9975, 0.9900, 0.9776, 0.8604]

n = len(x)

y = [[0.0 for _ in range(n)] for _ in range(n)]

for i in range(n):
    y[i][0] = f[i]

for i in range(1, n):
    for j in range(n - i):
        y[j][i] = y[j+1][i-1] - y[j][i-1]

xp = 0.0

index = -1
for i in range(n):
    if abs(x[i] - xp) < 1e-6:
        index = i
        break

if index == -1:
    print("Invalid calculation point.")
    exit()

h = x[1] - x[0]

sum_value = 0.0
sign = 1

for i in range(1, n - index):
    term = y[index][i] / i
    sum_value += sign * term
    sign = -sign 

first_derivative = sum_value / h

print(f"First derivative at x = {xp:.1f} is {first_derivative:.6f}")
