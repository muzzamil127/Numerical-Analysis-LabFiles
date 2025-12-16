import math

# Given differential equation: y' = 2 − e^(-4t) − 2y
def f(t, y):
    return 2 - math.exp(-4*t) - 2*y

def euler_method(t0, y0, h, t_end):
    t = t0
    y = y0
    results = []
    
    while t < t_end:
        y = y + h * f(t, y)
        t = round(t + h, 10)   # avoid floating-point drift
        results.append((t, y))
    return results

# initial condition
t0 = 0
y0 = 1
h = 0.1
t_end = 0.5

values = euler_method(t0, y0, h, t_end)

print("Euler Method Results:")
for t, y in values:
    print(f"t = {t:.1f}, y ≈ {y:.6f}")
