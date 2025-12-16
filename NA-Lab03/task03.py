import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

x = sp.Symbol('x', real=True)
f3 = x**3 - 3*x + 1
f3_prime = sp.diff(f3, x)

a, b = 0, 2
secant_slope = (f3.subs(x, b) - f3.subs(x, a)) / (b - a)

c_points = sp.solve(sp.Eq(f3_prime, secant_slope), x)
c_points = [c for c in c_points if a < c < b]

X = np.linspace(a, b, 400)
Y = [f3.subs(x, val) for val in X]

plt.plot(X, Y, label='f(x)')
plt.plot([a, b], [f3.subs(x, a), f3.subs(x, b)], 'r--', label='Secant Line')

for c in c_points:
    y_c = f3.subs(x, c)
    tangent_line = secant_slope * (X - float(c)) + float(y_c)
    plt.plot(X, tangent_line, '--', label=f'Tangent at c={float(c):.3f}')

plt.title('Mean Value Theorem: f(x)=x³−3x+1')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()
plt.grid(True)
plt.show()

print("Secant slope:", float(secant_slope))
print("Point(s) c where f'(c)=secant slope:", [float(c) for c in c_points])
