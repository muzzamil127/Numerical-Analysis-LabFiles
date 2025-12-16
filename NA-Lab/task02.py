def simpson_three_eight_from_values(data_points):
    # Number of subintervals
    n = len(data_points) - 1

    # Step size (h)
    h = data_points[1][0] - data_points[0][0]

    # Initial sum = f(x0) + f(xn)
    integral = data_points[0][1] + data_points[-1][1]

    # Apply Simpson 3/8 rule weights
    for i in range(1, n):
        if i % 3 == 0:
            integral += 2 * data_points[i][1]
        else:
            integral += 3 * data_points[i][1]

    # Final result
    return (3 * h / 8) * integral


# Given data points (x, f(x))
data_points = [
    (1.4, 4.0552), (1.6, 4.953), (1.8, 6.0436),
    (2.0, 7.3891), (2.2, 9.025), (2.4, 10.092),
    (2.6, 11.099)
]

result = simpson_three_eight_from_values(data_points)
print("Integral =", round(result, 6))
