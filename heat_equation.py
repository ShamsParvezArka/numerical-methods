# Demo Question:
# Solve the 1D heat equation u_t = u_xx for a rod of length 1,
# with initial condition u(x, 0) = sin(pi * x),
# and boundary conditions u(0, t) = 0, u(1, t) = 0.
# Use the explicit finite difference method with dx = 0.25, dt = 0.03125
# to find u(x, t) after 2 time steps.

import math

def heat_equation_explicit(L, T_steps, dx, dt):
    alpha = 1.0  # thermal diffusivity
    n = int(L / dx) + 1
    r = alpha * dt / dx**2

    if r > 0.5:
        print(f"Warning: stability condition violated (r = {r:.4f} > 0.5)")

    # Initial condition
    x = [i * dx for i in range(n)]
    u = [math.sin(math.pi * xi) for xi in x]

    print("Initial condition (t = 0):")
    print(["%.4f" % val for val in u])

    for step in range(1, T_steps + 1):
        u_new = u[:]
        for i in range(1, n - 1):
            u_new[i] = u[i] + r * (u[i + 1] - 2 * u[i] + u[i - 1])

        # Boundary conditions
        u_new[0] = 0
        u_new[-1] = 0

        u = u_new
        print(f"\nAfter time step {step} (t = {step * dt:.5f}):")
        print(["%.4f" % val for val in u])

    return u

L = 1
dx = 0.25
dt = 0.03125
T_steps = 2

heat_equation_explicit(L, T_steps, dx, dt)