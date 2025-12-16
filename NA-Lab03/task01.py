import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

x = sp.Symbol('x', real=True)
f1 = x**3 - 6*x**2 + 9*x + 1

f1_prime = sp.diff(f1, x)
critical_points = sp.solve(f1_prime, x)

interval = [0, 5]
points = [p for p in critical_points if interval[0] <= p <= interval[1]] + interval

values = [(p, f1.subs(x, p)) for p in points]

max_point = max(values, key=lambda t: t[1])
min_point = min(values, key=lambda t: t[1])

X = np.linspace(0, 5, 400)
Y = [f1.subs(x, val) for val in X]

plt.plot(X, Y, label='f(x)')
plt.scatter([max_point[0]], [max_point[1]], color='red', label='Maximum')
plt.scatter([min_point[0]], [min_point[1]], color='green', label='Minimum')
plt.title('Extreme Value Theorem: f(x)=x³−6x²+9x+1')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()
plt.grid(True)
plt.show()

print("Max at x =", float(max_point[0]), ", f(x) =", float(max_point[1]))
print("Min at x =", float(min_point[0]), ", f(x) =", float(min_point[1]))
