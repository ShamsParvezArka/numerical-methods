# Demo Question:
# Solve the ODE dy/dx = x + y, with initial condition y(0) = 1,
# using Euler's method with step size h = 0.1.
# Find the value of y at x = 0.4.

def f(x, y):
    return x + y

def euler_method(x0, y0, h, x_target):
    n_steps = round((x_target - x0) / h)
    x, y = x0, y0

    print(f"{'x':<10}{'y':<12}")
    print(f"{x:<10.4f}{y:<12.6f}")

    for _ in range(n_steps):
        y = y + h * f(x, y)
        x = x + h
        print(f"{x:<10.4f}{y:<12.6f}")

    return y

x0, y0, h, x_target = 0, 1, 0.1, 0.4
result = euler_method(x0, y0, h, x_target)
print(f"\nEstimated y at x = {x_target}: {result:.6f}")