# Demo Question:
# Given the following data (equally spaced x values):
# x : 0   1   2   3   4
# y : 1   2   9  28  65
# (generated from y = x^3 + 1)
# Estimate the value of y at x = 0.5 using Newton's forward difference interpolation.

def forward_difference_table(y):
    n = len(y)
    table = [y[:]]
    for i in range(1, n):
        prev = table[-1]
        diff = [prev[j + 1] - prev[j] for j in range(len(prev) - 1)]
        table.append(diff)
    return table

def newton_forward(x, y, x_value):
    n = len(x)
    h = x[1] - x[0]
    table = forward_difference_table(y)

    p = (x_value - x[0]) / h
    result = table[0][0]
    p_term = 1
    fact = 1

    for i in range(1, n):
        p_term *= (p - (i - 1))
        fact *= i
        result += (p_term * table[i][0]) / fact

    return result

x = [0, 1, 2, 3, 4]
y = [1, 2, 9, 28, 65]
x_value = 0.5

result = newton_forward(x, y, x_value)
print(f"Estimated value at x = {x_value}: {result:.6f}")