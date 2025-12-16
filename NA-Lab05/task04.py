import math

def g(x):
    return ((7 * x**2 + 6 * x - 1) / 2) ** (1/3)

x = 3.0
for i in range(50):
    x_new = g(x)

    if abs(x_new - x) < 1e-3:   # Convergence check
        break

    x = x_new

print("Root (Fixed Point): {:.3f}".format(x))
