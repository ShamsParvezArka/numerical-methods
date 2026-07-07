# System of equations:
# 2x1 +  x2 - 3x3 = 11
# 4x1 - 2x2 + 3x3 = 8
# -2x1 + 2x2 - x3 = -6

def gauss_elimination(A, b):
    n = len(b)

    # Forward elimination
    for i in range(n):
        # Partial pivoting
        max_row = max(range(i, n), key=lambda r: abs(A[r][i]))
        A[i], A[max_row] = A[max_row], A[i]
        b[i], b[max_row] = b[max_row], b[i]

        for j in range(i + 1, n):
            factor = A[j][i] / A[i][i]
            for k in range(i, n):
                A[j][k] -= factor * A[i][k]
            b[j] -= factor * b[i]

    # Back substitution
    x = [0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (b[i] - sum(A[i][j] * x[j] for j in range(i + 1, n))) / A[i][i]

    return x

A = [
    [2, 1, -3],
    [4, -2, 3],
    [-2, 2, -1],
]
b = [11, 8, -6]

solution = gauss_elimination(A, b)
print("Solution:")
for i, val in enumerate(solution, start=1):
    print(f"x{i} = {val:.6f}")