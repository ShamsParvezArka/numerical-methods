# Demo Question:
# Given the following data points (unequally spaced x values):
# x : 0   2    3    4
# y : 1   5   10   17
# (generated from y = x^2 + 1)
# Estimate the value of y at x = 1 using Lagrange interpolation.

def lagrange_interpolation(x, y, x_value):
    n = len(x)
    result = 0

    for i in range(n):
        term = y[i]
        for j in range(n):
            if j != i:
                term *= (x_value - x[j]) / (x[i] - x[j])
        result += term

    return result

x = [0, 2, 3, 4]
y = [1, 5, 10, 17]
x_value = 1

result = lagrange_interpolation(x, y, x_value)
print(f"Estimated value at x = {x_value}: {result:.6f}")