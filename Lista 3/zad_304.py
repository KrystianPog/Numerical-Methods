import numpy as np
import matplotlib.pyplot as plt


def B_matrix(size):
    matrix = np.zeros((size, size), dtype=float)

    for i in range(size):
        for j in range(size):
            if i == j:
                matrix[i, j] = 0.025 * (i + 1)

            if i == j + 1:
                matrix[i, j] = 5

    return matrix


if __name__ == "__main__":
    B = B_matrix(20)
    x_0 = np.ones((20, 1), dtype=float)
    x_1 = B @ x_0

    X = np.array([x_0, x_1], dtype=float)
    N = np.empty(100, dtype=float)

    for i in range(100):
        N[i] = np.linalg.norm(X[1], 2) / np.linalg.norm(x_0, 2)
        X[0], X[1] = X[1], B @ X[1]

    plt.scatter(range(1, 101), N)
    plt.axvline(x=26, color="C1")

    ticks = np.append([1], range(5, 101, 5))

    plt.xticks(ticks, ticks)
    plt.xlabel(rf"$k$")
    plt.ylabel(rf"$\eta_k$")
    plt.show()

    print(f"Lowest k for which eta < 1: {np.where(N <= 1)[0][0]}")
