import math

def pi_taylor(terms):
    sum_val = 0
    for n in range(terms):
        sum_val += ((-1) ** n) / (2 * n + 1)
    return 4 * sum_val

true_pi = math.pi
terms = 1000
approx_pi = pi_taylor(terms)
trunc_error = abs(true_pi - approx_pi)

print(f"Using {terms} terms:")
print("Approximated π:", approx_pi)
print("True π:        ", true_pi)
print("Truncation Error:", trunc_error)
