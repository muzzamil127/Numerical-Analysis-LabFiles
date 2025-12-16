import numpy as np

# ---- SQUARE ----
L, dL = 145.09, 0.001
Area_square = L**2
Perimeter_square = 4 * L
dA_square = 2 * L * dL
dP_square = 4 * dL

# ---- CIRCLE ----
r, dr = 324.90, 0.035
Area_circle = np.pi * r**2
Circum_circle = 2 * np.pi * r
dA_circle = 2 * np.pi * r * dr
dC_circle = 2 * np.pi * dr

# ---- TRIANGLE ----
s1, ds1 = 730.9, 0.003
s2, ds2 = 849.07, 0.007
base, dbase = 756.07, 0.004
h, dh = 900.07, 0.005

Perimeter_triangle = s1 + s2 + base
Area_triangle = 0.5 * base * h
dP_triangle = ds1 + ds2 + dbase
dA_triangle = 0.5 * (h * dbase + base * dh)

# ---- TRAPEZIUM ----
a, da = 670.39, 0.153 * 100
b, db = 849.07, 0.027 * 100
c, dc = 376.07, 0.174 * 100
d, dd = 716.07, 0.014 * 100
h, dh = 231.07, 0.025 * 100

Perimeter_trapezium = a + b + c + d
Area_trapezium = 0.5 * (a + b) * h
dP_trapezium = da + db + dc + dd
dA_trapezium = 0.5 * (h * (da + db) + (a + b) * dh)

# ---- OUTPUT ----
print("\nSQUARE → Area:", Area_square, "±", dA_square,
      " | Perimeter:", Perimeter_square, "±", dP_square)

print("CIRCLE → Area:", Area_circle, "±", dA_circle,
      " | Circumference:", Circum_circle, "±", dC_circle)

print("TRIANGLE → Area:", Area_triangle, "±", dA_triangle,
      " | Perimeter:", Perimeter_triangle, "±", dP_triangle)

print("TRAPEZIUM → Area:", Area_trapezium, "±", dA_trapezium,
      " | Perimeter:", Perimeter_trapezium, "±", dP_trapezium)
