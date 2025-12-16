def f(x, y):
    return y - 2 * x * x + 1

def predictor_corrector_method(t0, tn, y0, h):
    # Iterating until the final time tn is reached
    while (t0 < tn):
        # Calculating the next time step
        t1 = t0 + h

        # Predictor step to calculate the predicted value of y at t0
        p_y = y0 + h * f(t0, y0)

        # Corrector step to refine the value of y at t1
        c_y = y0 + (h / 2) * (f(t0, y0) + f(t1, p_y))

        # Updating the t and y value for the next iteration
        t0 = t1
        y0 = c_y

    return y0

# initial values
t0 = 0        # initial value of t
y0 = 0.5      # initial value of y
h = 0.2       # step size
tn = 1        # value of x at which we need approximation

# Printing the final value of y at tn using Predictor-Corrector method
print("The final value of y at t =", tn, "is:", predictor_corrector_method(t0, tn, y0, h))
