import math

def g(x):
    return (1 + math.cos(x)) / 3

x = 0.5
for i in range(50):
    x_new = g(x)

    if abs(x_new - x) < 1e-3:   # Convergence check
        break

    x = x_new

print("Root (Fixed Point): {:.3f}".format(x))
