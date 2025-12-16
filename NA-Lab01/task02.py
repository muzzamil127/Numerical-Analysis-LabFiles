def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

# User input
n = int(input("Enter a non-negative integer: "))

# Validation and output
if n < 0:
    print("Factorial is not defined for negative numbers.")
else:
    print(f"The factorial of {n} is {factorial(n)}")
