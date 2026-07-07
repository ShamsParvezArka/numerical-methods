# Demo Question:
# Solve the following system of equations using Gauss Jordan method:
# x1 + x2 + x3 = 6
# 2x1 - x2 + x3 = 3
# x1 + 2x2 - x3 = 2

def gauss_jordan(A, b):
    n = len(b)
    # Build augmented matrix
    aug = [A[i] + [b[i]] for i in range(n)]

    for i in range(n):
        # Partial pivoting
        max_row = max(range(i, n), key=lambda r: abs(aug[r][i]))
        aug[i], aug[max_row] = aug[max_row], aug[i]

        # Normalize pivot row
        pivot = aug[i][i]
        aug[i] = [val / pivot for val in aug[i]]

        # Eliminate all other rows
        for j in range(n):
            if j != i:
                factor = aug[j][i]
                aug[j] = [aug[j][k] - factor * aug[i][k] for k in range(n + 1)]

    x = [aug[i][n] for i in range(n)]
    return x

A = [
    [1, 1, 1],
    [2, -1, 1],
    [1, 2, -1],
]
b = [6, 3, 2]

solution = gauss_jordan(A, b)
print("Solution:")
for i, val in enumerate(solution, start=1):
    print(f"x{i} = {val:.6f}")