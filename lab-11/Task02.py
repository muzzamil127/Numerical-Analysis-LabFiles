import math

# Differential equation
def f(t, y):
    return -(0.5)*math.exp(t/2)*math.sin(5*t) + 5*math.exp(t/2)*math.cos(5*t) + y

def improved_euler(t0, y0, h, t_end):
    t = t0
    y = y0
    while t < t_end:
        # predictor
        y_pred = y + h * f(t, y)
        
        # corrector
        y = y + (h/2) * (f(t, y) + f(t + h, y_pred))
        
        t = round(t + h, 10)
    return y

# values required
targets = [1, 2, 3, 4, 5]
steps = [0.1, 0.05, 0.01, 0.005, 0.001]

print("Improved Euler Method Results:\n")

for h in steps:
    print(f"Step size h = {h}")
    for t_end in targets:
        y_approx = improved_euler(0, 0, h, t_end)
        print(f"  t = {t_end}, y ≈ {y_approx:.6f}")
    print()
