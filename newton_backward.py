# Demo Question:
# Given the following data (equally spaced x values):
# x : 0   1   2   3   4
# y : 1   2   9  28  65
# (generated from y = x^3 + 1)
# Estimate the value of y at x = 3.5 using Newton's backward difference interpolation.

def backward_difference_table(y):
    n = len(y)
    table = [y[:]]
    for i in range(1, n):
        prev = table[-1]
        diff = [prev[j] - prev[j - 1] for j in range(1, len(prev))]
        table.append(diff)
    return table

def newton_backward(x, y, x_value):
    n = len(x)
    h = x[1] - x[0]
    table = backward_difference_table(y)

    p = (x_value - x[-1]) / h
    result = table[0][-1]
    p_term = 1
    fact = 1

    for i in range(1, n):
        p_term *= (p + (i - 1))
        fact *= i
        result += (p_term * table[i][-1]) / fact

    return result

x = [0, 1, 2, 3, 4]
y = [1, 2, 9, 28, 65]
x_value = 3.5

result = newton_backward(x, y, x_value)
print(f"Estimated value at x = {x_value}: {result:.6f}")