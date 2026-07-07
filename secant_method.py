def f(x):
    return x**6 - x - 1

def secant(x0, x1, tol=1e-6, max_iter=100):
    print(f"{'Iter':<6}{'x0':<12}{'x1':<12}{'x2':<12}{'f(x2)':<12}")
    for i in range(1, max_iter + 1):
        f0, f1 = f(x0), f(x1)

        if f1 - f0 == 0:
            print("Division by zero. No solution found.")
            return None

        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        f2 = f(x2)
        print(f"{i:<6}{x0:<12.6f}{x1:<12.6f}{x2:<12.6f}{f2:<12.6f}")

        if abs(x2 - x1) < tol:
            return x2

        x0, x1 = x1, x2

    return x2

root = secant(1, 2)
print(f"\nApproximate root: {root:.6f}")