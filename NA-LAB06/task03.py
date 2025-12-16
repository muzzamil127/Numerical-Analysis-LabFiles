n = 5
x = [50, 100, 150, 200, 250]
y_values = [618, 724, 805, 906, 1032]

y = []
for val in y_values:
    y.append([val] + [0] * (n - 1))

for i in range(1, n):
    for j in range(n - 1, i - 1, -1):
        y[j][i] = round(y[j][i - 1] - y[j - 1][i - 1], 6)


def calculate_u_product(u, i):
    if i == 0:
        return 1
    product = u
    for k in range(1, i):
        product *= (u + k)
    return product


def factorial(n):
    f = 1
    for i in range(2, n + 1):
        f *= i
    return f


def interpolate(x, y, n, value):
    h = x[1] - x[0]
    u = (value - x[n - 1]) / h
    sum_ = y[n - 1][0]

    for i in range(1, n):
        numerator = calculate_u_product(u, i)
        leading_difference = y[n - 1][i]
        term = (numerator * leading_difference) / factorial(i)
        sum_ += term

    return round(sum_, 6)


def display_backward_difference_table(x, y, n):
    print("\nBackward Difference Table:")
    print("x\t\ty\t\tNabla y\t\tNabla^2 y\tNabla^3 y\tNabla^4 y")

    for i in range(n):
        print(f"{x[i]:<5}", end="\t")
        for j in range(i + 1):
            print(f"{y[i][j]:<10}", end="\t")
        print("")


display_backward_difference_table(x, y, n)

value = float(input("\nEnter the value to interpolate at: "))
result = interpolate(x, y, n, value)

print(f"Value at {value} is {result}")
