import math

def f(x):
    return 3 * x - math.cos(x) - 1

def bisection(a, b, tol=1e-6, max_iter=100):
    if f(a) * f(b) >= 0:
        print("Bisection method fails. f(a) and f(b) must have opposite signs.")
        return None

    print(f"{'Iter':<6}{'a':<12}{'b':<12}{'c':<12}{'f(c)':<12}")
    for i in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        print(f"{i:<6}{a:<12.6f}{b:<12.6f}{c:<12.6f}{fc:<12.6f}")

        if abs(fc) < tol or (b - a) / 2 < tol:
            return c

        if f(a) * fc < 0:
            b = c
        else:
            a = c

    return c

root = bisection(0, 1)
print(f"\nApproximate root: {root:.6f}")