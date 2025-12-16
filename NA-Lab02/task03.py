import math

def int_sqrt(n, iterations=10):
    x = n
    for _ in range(iterations):
        x = (x + n / x) // 2
    return int(x)

numbers = [57.90, 104.45, 66.90, 29.67, 53.67]

for num in numbers:
    float_sqrt = math.sqrt(num)
    int_sqrt_val = int_sqrt(num)
    error = abs(float_sqrt - int_sqrt_val)

    print(f"Number: {num}")
    print(f"  math.sqrt → {float_sqrt}")
    print(f"  int sqrt  → {int_sqrt_val}")
    print(f"  Rounding Error → {error}\n")
