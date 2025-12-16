import numpy as np
import matplotlib.pyplot as plt

f2 = lambda x: x**3 - x - 2

a, b = 1, 2
fa, fb = f2(a), f2(b)

for i in range(20):
    mid = (a + b) / 2
    fm = f2(mid)
    if fa * fm < 0:
        b = mid
        fb = fm
    else:
        a = mid
        fa = fm

root = (a + b) / 2

X = np.linspace(1, 2, 400)
Y = [f2(val) for val in X]

plt.plot(X, Y, label='f(x)=x³−x−2')
plt.axhline(0, linestyle='--')
plt.scatter([root], [f2(root)], label=f'Root ≈ {root:.4f}')
plt.title('Intermediate Value Theorem: Root of f(x)=x³−x−2')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()
plt.grid(True)
plt.show()

print("Root ≈", root)
