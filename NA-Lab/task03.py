def trapezoidal_rule_uneven(data_points):
    integral = 0.0

    # Loop through each pair of consecutive points
    for i in range(len(data_points) - 1):
        x0, y0 = data_points[i]
        x1, y1 = data_points[i + 1]

        # Step size (unequal spacing)
        h = x1 - x0

        # Trapezoidal formula for uneven intervals
        integral += 0.5 * h * (y0 + y1)

    return integral


# Given data points (x, f(x))
data_points = [
    (0.0, 0.200000),
    (0.12, 1.309729),
    (0.22, 1.305241),
    (0.32, 1.743393),
    (0.36, 2.074903),
    (0.40, 2.456000),
    (0.44, 2.842985),
    (0.54, 3.507297),
    (0.64, 3.181929),
    (0.70, 2.363000),
    (0.80, 0.232000)
]

result = trapezoidal_rule_uneven(data_points)
print("Approximate integral =", round(result, 6))
