import math

def f(x):
    return math.exp(x)

def simpsons_3_8(a, b, n):
    if n % 3 != 0:
        raise ValueError("n must be a multiple of 3 for Simpson's 3/8 rule.")

    h = (b - a) / n
    result = f(a) + f(b)

    for i in range(1, n):
        x = a + i * h
        if i % 3 == 0:
            result += 2 * f(x)
        else:
            result += 3 * f(x)

    result *= 3 * h / 8
    return result

a, b, n = 0, 1, 6
integral = simpsons_3_8(a, b, n)
print(f"Integral value using Simpson's 3/8 rule (n={n}): {integral:.6f}")