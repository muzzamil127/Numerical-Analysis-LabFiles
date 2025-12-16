import math

def f(x):
    return x - 2 * math.sin(x) - 3

def df(x):
    return 1 - 2 * math.cos(x)

x = 4
for i in range(20):
    x_new = x - f(x) / df(x)

    if abs(x_new - x) < 1e-5:  # Convergence check
        break

    x = x_new

print("Root (Newton-Raphson): {:.5f}".format(x))
