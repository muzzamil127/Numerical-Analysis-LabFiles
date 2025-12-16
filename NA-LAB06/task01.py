n = 5
x = [0.10, 0.15, 0.20, 0.25, 0.30]
y_values = [0.1003, 0.1511, 0.2027, 0.2553, 0.3093]

y = []
for val in y_values:
    y.append([val] + [0] * (n - 1))

for i in range(1, n):
    for j in range(n - i):
        y[j][i] = round(y[j + 1][i - 1] - y[j][i - 1], 6)

def calculate_u_product(u, i):
    if i == 0:
        return 1
    product = u
    for k in range(1, i):
        product *= (u - k)
    return product

def factorial(n):
    f = 1
    for i in range(2, n + 1):
        f *= i
    return f

def interpolate(x, y, n, value):
    h = x[1] - x[0]
    u = (value - x[0]) / h
    sum_ = y[0][0]

    for i in range(1, n):
        numerator = calculate_u_product(u, i)
        leading_difference = y[0][i]
        term = (numerator * leading_difference) / factorial(i)
        sum_ += term

    return round(sum_, 6)

def display_forward_difference_table(x, y, n):
    print("\nForward Difference Table:")
    print("x\t\ty\t\tΔy\t\tΔ²y\t\tΔ³y\t\tΔ⁴y")

    for i in range(n):
        print(f"{x[i]:<6}", end="\t")
        for j in range(n - i):
            print(f"{y[i][j]:<10}", end="\t")
        print("")

display_forward_difference_table(x, y, n)

value = float(input("\nEnter the value to interpolate at: "))
result = interpolate(x, y, n, value)
print(f"Value at {value} is {result}")
