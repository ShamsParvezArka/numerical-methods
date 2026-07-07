def f(x):
    return 1 / (1 + x**2)

def trapezoidal(a, b, n):
    h = (b - a) / n
    result = f(a) + f(b)

    for i in range(1, n):
        x = a + i * h
        result += 2 * f(x)

    result *= h / 2
    return result

a, b, n = 0, 12, 6
integral = trapezoidal(a, b, n)
print(f"Integral value using Trapezoidal rule (n={n}): {integral:.6f}")