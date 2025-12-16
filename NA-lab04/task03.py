def f(x):
    return ((x - 4)**2) / (x + 2)

a, b = -2.5, -1.0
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
