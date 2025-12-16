import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

x = sp.Symbol('x', real=True)
f = x**4 - 4*x**3 + 10
f_prime = sp.diff(f, x)

a, b = 0, 3
critical_points = sp.solve(f_prime, x)
ev_points = [p for p in critical_points if float(a) <= float(p) <= float(b)] + [a, b]
ev_values = [(p, f.subs(x, p)) for p in ev_points]
max_ev = max(ev_values, key=lambda t: t[1])
min_ev = min(ev_values, key=lambda t: t[1])

secant_slope = (f.subs(x, b) - f.subs(x, a)) / (b - a)
mvt_points = sp.solve(sp.Eq(f_prime, secant_slope), x)
mvt_points = [float(p) for p in mvt_points if float(a) < float(p) < float(b)]

X = np.linspace(a, b, 400)
Y = [f.subs(x, val) for val in X]

plt.plot(X, Y, label='f(x)=x⁴−4x³+10')
plt.scatter([float(max_ev[0])], [float(max_ev[1])], color='red', label='EVT Maximum')
plt.scatter([float(min_ev[0])], [float(min_ev[1])], color='green', label='EVT Minimum')

for c in mvt_points:
    plt.scatter([c], [float(f.subs(x, c))], color='orange', label=f'MVT Point c={c:.3f}')

plt.title('Comparison of EVT and MVT Points for f(x)=x⁴−4x³+10')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()
plt.grid(True)
plt.show()

print("EVT Maximum: (x =", float(max_ev[0]), ", f(x) =", float(max_ev[1]), ")")
print("EVT Minimum: (x =", float(min_ev[0]), ", f(x) =", float(min_ev[1]), ")")
print("MVT Point(s):", mvt_points)
