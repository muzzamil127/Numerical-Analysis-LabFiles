import pandas as pd
def lagrange_poly_eval(x_coords, y_coords, x_point):
    y_point = 0.0
    n = len(x_coords)
    for i in range(n):
        current_term = y_coords[i]
        for j in range(n):
            if i != j:
                ratio = (x_point - x_coords[j]) / (x_coords[i] - x_coords[j])
                current_term *= ratio
        y_point += current_term
    return y_point
try:
    data_frame = pd.read_excel("salary-data.xlsx") 
    experience_x = data_frame['YearsExperience'].values
    salary_y = data_frame['Salary'].values
    target_experience = float(input("Enter number of years of experience: "))
    estimated_salary = lagrange_poly_eval(experience_x, salary_y, target_experience)
    print(f"Estimated salary for {target_experience:.1f} years of experience = {estimated_salary:.2f}")

except FileNotFoundError:
    print("Error: File not found.")
except ValueError:
    print("Invalid input.")
