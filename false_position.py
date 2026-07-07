def f(x):
    return x**3 - x - 4

def false_position(a, b, tol=1e-6, max_iter=100):
    if f(a) * f(b) >= 0:
        print("False position method fails. f(a) and f(b) must have opposite signs.")
        return None

    print(f"{'Iter':<6}{'a':<12}{'b':<12}{'c':<12}{'f(c)':<12}")
    c_old = a
    for i in range(1, max_iter + 1):
        c = (a * f(b) - b * f(a)) / (f(b) - f(a))
        fc = f(c)
        print(f"{i:<6}{a:<12.6f}{b:<12.6f}{c:<12.6f}{fc:<12.6f}")

        if abs(fc) < tol or abs(c - c_old) < tol:
            return c

        if f(a) * fc < 0:
            b = c
        else:
            a = c
        c_old = c

    return c

root = false_position(1, 2)
print(f"\nApproximate root: {root:.6f}")