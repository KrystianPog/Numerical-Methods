import numpy as np
from LinearEquations import LinearEquations


def hilbert_matrix(size):
    matrix = np.empty((size, size), dtype=np.float64)

    for i in range(size):
        for j in range(size):
            matrix[i, j] = 1 / (i + j + 1)

    return matrix


if __name__ == "__main__":
    matrix = hilbert_matrix(5)

    free_elements = np.matrix(
        [
            [5.0],
            [4.0],
            [3.0],
            [2.0],
            [1.0],
        ],
        dtype=np.float64,
    )

    LE = LinearEquations(matrix)

    print(
        f"Implemented solution:\n{LE.iteracyjne_poprawiane_rozwiązań(free_elements).T}"
    )
    print(f"Numpy solution:\n{np.linalg.solve(matrix, free_elements).T}")
