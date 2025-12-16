# Defining a differential equation dy/dx = (x + y + xy)
def func(x, y):
    return (x + y + x * y)

# Function for euler formula
def euler_method(t0, y, h, t):
    # Iterating till the point at which we need approximation
    while t0 < t:
        y += h * func(t0, y)
        t0 += h
    # Printing approximation
    print("Approximate solution at t =", t, " is ", "%.4f" % y)

# Initial Values
t0 = 0
y0 = 1
h = 0.025
t = 0.1  # Value of x atpy which we need approximation

euler_method(t0, y0, h, t)
