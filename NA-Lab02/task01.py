import numpy as np

actual = np.array([19.0098, 160.902, 65.0567, 76.9860])
measured = np.array([20.0001, 166.802, 65.0001, 75.0000])

# Calculate errors
absolute_error = np.abs(actual - measured)
relative_error = absolute_error / np.abs(actual)

# Display results
print("Actual Values:    ", actual)
print("Measured Values:  ", measured)
print("\nAbsolute Errors:  ", absolute_error)
print("Relative Errors:  ", relative_error)
