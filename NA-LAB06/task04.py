n = int(input("Enter the number of data points: "))

x = []
y = []

for i in range(n):
    x_val = float(input(f"Enter x[{i}]: "))
    y_val = float(input(f"Enter y[{i}]: "))

    x.append(x_val)
    y.append([0] * n)
    y[i][0] = y_val

for i in range(1, n):
    for j in range(n - 1, n - i, -1):
        y[j][i] = y[j][i - 1] - y[j - 1][i - 1]


def calculate_u(u, n):
    temp = u
    for i in range(1, n):
        temp *= (u + i)
    return temp


def factorial(n):
    f = 1
    for i in range(2, n + 1):
        f *= i
    return f


def interpolate(x, y, n, value):
    sum_ = y[n - 1][0]
    u = (value - x[n - 1]) / (x[1] - x[0])

    for i in range(1, n):
        sum_ += (calculate_u(u, i) * y[n - 1][i]) / factorial(i)

    return round(sum_, 6)


def display_backward_difference_table(x, y, n):
    print("\nBackward Difference Table:")
    for i in range(n):
        print(x[i], end="\t")
        for j in range(i + 1):
            print(y[i][j], end="\t")
        print("")


display_backward_difference_table(x, y, n)

value = float(input("\nEnter the value to interpolate at: "))
result = interpolate(x, y, n, value)

print(f"Value at {value} is {result}")
