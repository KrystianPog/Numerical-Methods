import numpy as np
from copy import deepcopy


_MATRIX_IS_NOT_SQUARE = "Given matrix is not square"
_CANNOT_SOLVE_SYSTEM = "Cannot solve given system of linear equations"
_INPROPER_SYSTEM = "Given system of linear equations is not proper"


class LinearEquations:
    def __init__(self, matrix):
        self.matrix = matrix
        self.P = None
        self.U = None
        self.L = None

    def _prepare_matrix(self):
        if not self._validate():
            raise ValueError(_MATRIX_IS_NOT_SQUARE)

        matrix = deepcopy(self.matrix)
        n = matrix.shape[0]

        P = np.diag(np.ones(n))

        for k in range(0, n - 1):
            current_max = abs(matrix[k, k])
            current_index = k

            for j in range(k + 1, n):
                if (value := abs(matrix[j, k])) > current_max:
                    current_max = value
                    current_index = j

            if current_max == 0.0:
                raise ValueError(_CANNOT_SOLVE_SYSTEM)

            else:
                placeholder = deepcopy(matrix[k, :])
                matrix[k, :] = matrix[current_index, :]
                matrix[current_index, :] = placeholder
                placeholder = deepcopy(P[k, :])
                P[k, :] = P[current_index, :]
                P[current_index, :] = placeholder

        self.P = P

        return matrix

    def _gaussian_elimination(self, matrix, free_elements):
        matrix, free_elements = deepcopy(matrix), self.P @ deepcopy(free_elements)
        n = matrix.shape[0]

        for k in range(0, n - 1):
            for i in range(k + 1, n):
                if matrix[i, k] != 0.0:
                    lamb = matrix[i, k] / matrix[k, k]
                    matrix[i, k:n] = matrix[i, k:n] - lamb * matrix[k, k:n]
                    free_elements[i] = free_elements[i] - lamb * free_elements[k]

        for k in range(n - 1, -1, -1):
            free_elements[k] = (
                free_elements[k]
                - np.dot(matrix[k, k + 1 : n], free_elements[k + 1 : n])
            ) / matrix[k, k]

        return free_elements

    def solve_equations(self, free_elements):
        if not self._validate(free_elements):
            raise ValueError(_INPROPER_SYSTEM)

        if self.P is None or self.L is None or self.U is None:
            matrix = self._prepare_matrix()

            return self._gaussian_elimination(matrix, free_elements)

        else:
            new_elements = self._gaussian_elimination(self.L, free_elements)

            return self._gaussian_elimination(self.U, new_elements)

    def LU_decomposition(self):
        if self.P is not None and self.L is not None and self.U is not None:
            return (self.P, self.L, self.U)

        if not self._validate():
            raise ValueError(_MATRIX_IS_NOT_SQUARE)

        matrix = self._prepare_matrix()

        n = self.matrix.shape[0]

        L = np.zeros((n, n))

        for k in range(0, n):
            Lk = np.diag(np.ones(n))
            for i in range(k, n):
                Lk[i, k] = -matrix[i, k] / matrix[k, k]
            L[:, k] = Lk[:, k]

            matrix = Lk @ matrix

        self.L = L
        self.U = matrix

        return (self.P, self.L, self.U)

    def determinant(self):
        if not self._validate():
            raise ValueError(_MATRIX_IS_NOT_SQUARE)

        if self.P is None or self.L is None or self.U is None:
            self.LU_decomposition()

        n = self.U.shape[0]
        p = 0
        det = 1
        for i in range(n):
            det *= self.U[i, i] * self.L[i, i]
            if self.P[i, i] == 0:
                p += 1

        return (-1) ** (max(0, p - 1)) * det

    def inverse(self):
        if not self._validate():
            raise ValueError(_MATRIX_IS_NOT_SQUARE)

        return self.solve_equations(np.identity(self.matrix.shape[0]))

    def _validate(self, free_elements=None):
        matrix_shape = self.matrix.shape

        if free_elements is not None:
            return (
                matrix_shape[0] == matrix_shape[1]
                and matrix_shape[1] == free_elements.shape[0]
            )

        return matrix_shape[0] == matrix_shape[1]
