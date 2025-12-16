import math

def f(x):
    return math.exp(x) * (3.2 * math.sin(x) - 0.5 * math.cos(x))

a, b = 3, 4
fa, fb = f(a), f(b)

if fa * fb > 0:
    print("No root found in this interval.")
else:
    for i in range(20):
        c = (a * fb - b * fa) / (fb - fa)   # False Position formula
        fc = f(c)

        if abs(fc) < 1e-6:   # Convergence check
            break

        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc

    print("Approximate root (False Position):", c)
