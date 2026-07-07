def f(x):
    return x**3 - 5 * x + 3

def f_prime(x):
    return 3 * x**2 - 5

def newton_raphson(x0, tol=1e-6, max_iter=100):
    print(f"{'Iter':<6}{'x':<12}{'f(x)':<12}")
    x = x0
    for i in range(1, max_iter + 1):
        fx = f(x)
        fpx = f_prime(x)

        if fpx == 0:
            print("Derivative is zero. No solution found.")
            return None

        x_new = x - fx / fpx
        print(f"{i:<6}{x:<12.6f}{fx:<12.6f}")

        if abs(x_new - x) < tol:
            return x_new

        x = x_new

    return x

root = newton_raphson(1)
print(f"\nApproximate root: {root:.6f}")