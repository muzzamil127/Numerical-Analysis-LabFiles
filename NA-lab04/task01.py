import math

def f(x):
    return x**3 - 9*x + 1

a, b = 2, 4
fa, fb = f(a), f(b)

if fa * fb > 0:
    print("No root found in this interval.")
else:
    for i in range(20):
        mid = (a + b) / 2
        fm = f(mid)

        if fa * fm < 0:
            b = mid
            fb = fm
        else:
            a = mid
            fa = fm

    print("Approximate root (Bisection):", mid)
