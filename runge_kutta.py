# Demo Question:
# Solve the ODE dy/dx = x + y, with initial condition y(0) = 1,
# using the Runge-Kutta 4th order method with step size h = 0.1.
# Find the value of y at x = 0.4.

def f(x, y):
    return x + y

def runge_kutta_4(x0, y0, h, x_target):
    n_steps = round((x_target - x0) / h)
    x, y = x0, y0

    print(f"{'x':<10}{'y':<12}")
    print(f"{x:<10.4f}{y:<12.6f}")

    for _ in range(n_steps):
        k1 = h * f(x, y)
        k2 = h * f(x + h / 2, y + k1 / 2)
        k3 = h * f(x + h / 2, y + k2 / 2)
        k4 = h * f(x + h, y + k3)

        y = y + (k1 + 2 * k2 + 2 * k3 + k4) / 6
        x = x + h

        print(f"{x:<10.4f}{y:<12.6f}")

    return y

x0, y0, h, x_target = 0, 1, 0.1, 0.4
result = runge_kutta_4(x0, y0, h, x_target)
print(f"\nEstimated y at x = {x_target}: {result:.6f}")