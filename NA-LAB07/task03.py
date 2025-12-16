# Function for Lagrange Interpolation
def lagrange_interpolation(x, y, n, x_value):
    result = 0.0
    # Iterate through each data point
    for i in range(n):
        term = y[i]
        for j in range(n):
            if j != i:
                term *= (x_value - x[j]) / (x[i] - x[j])
        result += term
    return result
# Input the number of known data points
n = int(input("Enter the number of known data points: "))
# Input x and y values
x = []
y = []
for i in range(n):
    x_val = float(input(f"Enter x{i + 1}: "))
    y_val = float(input(f"Enter y{i + 1}: "))
    x.append(x_val)
    y.append(y_val)
# Input the x value for interpolation
x_value = float(input("Enter the x value for interpolation: "))
# Calculate and display result
interpolated_value = lagrange_interpolation(x, y, n, x_value)
print(f"Interpolated value at {x_value} is: {interpolated_value}")
