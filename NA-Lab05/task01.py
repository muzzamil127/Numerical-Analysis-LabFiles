import math

def f(x):
    return math.cos(x) - x * math.exp(x)

def df(x):
    return -math.sin(x) - math.exp(x) - x * math.exp(x)

x = 1
for i in range(20):
    x_new = x - f(x) / df(x)

    if abs(x_new - x) < 1e-5:   # Convergence check
        break

    x = x_new

print("Root (Newton-Raphson): {:.5f}".format(x))
