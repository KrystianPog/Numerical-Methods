import numpy as np
import cProfile
from LinearEquations import LinearEquations


def special_matrix(size):
    matrix = np.zeros((size, size), dtype=float)

    for i in range(size):
        for j in range(size):
            if i == j:
                matrix[i, j] = 4

            if i + 1 == j or i == j + 1:
                matrix[i, j] = -1

    matrix[0, size - 1] = 1
    matrix[size - 1, 0] = 1

    return matrix


def special_free_elements(size):
    free_elements = np.zeros((size, 1), dtype=float)
    free_elements[size - 1, 0] = 100

    return free_elements


if __name__ == "__main__":
    matrix = special_matrix(20)

    free_elements = special_free_elements(20)

    LE = LinearEquations(matrix)

    print(f"Gauss-Seidel method solution:\n{LE.gauss_seidel_method(free_elements).T}")

    cProfile.run("LE.gauss_seidel_method(free_elements).T")
