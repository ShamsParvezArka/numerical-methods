import math

def f(x):
    return math.sqrt(math.cos(x))

def simpsons_1_3(a, b, n):
    if n % 2 != 0:
        raise ValueError("n must be even for Simpson's 1/3 rule.")

    h = (b - a) / n
    result = f(a) + f(b)

    for i in range(1, n):
        x = a + i * h
        if i % 2 == 0:
            result += 2 * f(x)
        else:
            result += 4 * f(x)

    result *= h / 3
    return result

a, b, n = 0, math.pi / 2, 6
integral = simpsons_1_3(a, b, n)
print(f"Integral value using Simpson's 1/3 rule (n={n}): {integral:.6f}")