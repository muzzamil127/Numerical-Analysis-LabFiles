def f(x):
    return 0.5 + 25*x - 200*x**2 + 675*x**3 - 900*x**4 + 400*x**5

def simpson_three_eight(a, b, n):
    h = (b - a) / n
    integral = f(a) + f(b)

    for i in range(1, n):
        x = a + i * h
        if i % 3 == 0:
            integral += 2 * f(x)
        else:
            integral += 3 * f(x)

    return (3 * h / 8) * integral


a = 0
b = 0.8
n = 3

result = simpson_three_eight(a, b, n)
print("Integral:", round(result, 6))
